# Deterministic Telemetry Storage: Journaling, Write-Ahead Logging, `fsync` Latency & Crash Consistency

## Learning aims

Autonomous experiments run for hours or days generating irreplaceable assay logs, calibration snapshots, and actuator audit trails. If a laboratory power supply trips or a controller kernel panics mid-write, naive buffered file updates corrupt metadata structures, leave half-written **torn records**, or lose minutes of data that POSIX `write()` had already acknowledged into volatile RAM. Yet calling synchronous `fsync()` on every sample inside a fast control loop destroys real-time determinism because NVMe/SSD garbage collection can stall a single flush for milliseconds.

In this module you will analyze **crash-consistency invariants** across metadata journaling, ordered journaling, and **Write-Ahead Logging (WAL)**, derive **group-commit `fsync()` amortization**, **Write Amplification Factor (WAF)**, SSD endurance lifetimes, and crash-replay times, verify the `fsync` batching sweep and reconcile `data/wal-fsync-quorum-telemetry-synthetic.csv`, and architect asynchronous lock-free telemetry decoupling.

## Volatile write buffering, journaling modes, and Write-Ahead Logging

A POSIX `write()` syscall copies bytes from user space into the kernel's **volatile DRAM page cache** and returns immediately; it offers **zero durability guarantee** across power loss. Even after the kernel dispatches block writes to an SSD, the drive's internal volatile DRAM write cache can reorder sectors freely unless the OS issues an explicit flush barrier (`fsync()` / NVMe `Flush` / Force Unit Access `FUA`)—and creating a brand-new file also requires calling `fsync()` on its parent *directory* so the directory entry survives a crash!

Updating multi-block filesystem structures (inode, free-space bitmap, data block) in place risks partial updates across crashes. Operating systems and embedded databases protect crash consistency via **journaling** and **Write-Ahead Logging (WAL)**:

- **Metadata-only journaling (`writeback`):** Logs filesystem metadata updates atomically, but allows data blocks to flush *after* metadata commits—meaning a power cut can expose uninitialized garbage bytes inside newly allocated telemetry files.
- **Ordered journaling (`ext4 data=ordered`):** Forces data blocks to hit non-volatile storage *before* committing the metadata transaction in the journal, preventing garbage exposure while writing user data only once.
- **Full data journaling / WAL:** Appends every new telemetry record (with sequence number and CRC32C checksum) sequentially to an append-only log, persists a checksummed commit marker via `fsync()`, and only *later* checkpoints pages to their home locations. On reboot after a power loss, crash recovery scans the WAL forward from the last checkpoint: every complete checksummed transaction is replayed (**REDO**), while any trailing partial/uncommitted record lacking a valid commit marker is cleanly discarded.

## Derivation: group-commit amortization, write amplification, SSD wear, and replay

### 1. Group-commit `fsync()` latency amortization

Executing a separate `fsync()` per telemetry record pays full non-volatile flush latency $t_{\mathrm{sync}}$ (hundreds of microseconds on NVMe, several milliseconds on SD/eMMC) on every sample. Under **group commit**, a dedicated background logger thread accumulates $B$ records arriving via an SPSC ring buffer into one sequential log write followed by a single `fsync()`, amortizing per-record flush latency inversely with batch size:

$$
t_{\mathrm{rec}}(B) = \frac{t_{\mathrm{sync}}}{B}.
$$

Across batch sizes $B = 1, 4, 16$ with $t_{\mathrm{sync}} = 400.0\ \mu\mathrm{s}$, amortized per-record latency drops cleanly from $400.0\ \mu\mathrm{s}$ to $100.0\ \mu\mathrm{s}$ to $25.0\ \mu\mathrm{s}$—at the cost of an explicit bounded durability window (at most $B - 1$ uncommitted records lost if power fails immediately before the next flush).

### 2. Write Amplification Factor (WAF) and flash endurance

Writing a logical payload of size $L_{\mathrm{log}}$ through a full-data journal or WAL writes the payload to the log, appends commit/checksum metadata $L_{\mathrm{meta}}$, and later checkpoints the payload to its final home block ($L_{\mathrm{phys}} = 2 L_{\mathrm{log}} + L_{\mathrm{meta}}$). The **Write Amplification Factor (WAF)** is:

$$
\mathrm{WAF} = \frac{L_{\mathrm{phys}}}{L_{\mathrm{log}}}.
$$

Flash SSD cells wear out after a rated number of Program/Erase (P/E) cycles $N_{\mathrm{PE}}$. For a drive of capacity $C_{\mathrm{drive}}$ sustaining continuous logical write throughput $R_{\mathrm{log}}$ with total write amplification $\mathrm{WAF}$, the physical write rate is $R_{\mathrm{phys}} = \mathrm{WAF} \cdot R_{\mathrm{log}}$, and theoretical continuous write endurance lifetime is:

$$
T_{\mathrm{endurance}} = \frac{C_{\mathrm{drive}}\,N_{\mathrm{PE}}}{\mathrm{WAF}\cdot R_{\mathrm{log}}}.
$$

### 3. Crash-recovery WAL replay time and telemetry CSV reconciliation

During startup recovery, if $N_{\mathrm{comm}}$ committed records exist after the latest checkpoint (ignoring $N_{\mathrm{uncomm}}$ torn or uncommitted trailing records) and the recovery engine replays $r_{\mathrm{replay}}$ records per millisecond, crash-recovery duration is:

$$
T_{\mathrm{recov}} = \frac{N_{\mathrm{comm}}}{r_{\mathrm{replay}}}.
$$

Our synthetic dataset `data/wal-fsync-quorum-telemetry-synthetic.csv` records four replicate trials (`samples = 4`) across three durability tiers (`sync_single`, `wal_group_8`, and `quorum_3node_wal`), tagged `synthetic-original`:
- **`sync_single`**: `commit_ms` mean $= 0.40\ \mathrm{ms}$, `per_record_us` mean $= 400.0\ \mu\mathrm{s}$.
- **`wal_group_8`** (8-record local WAL group commit): `commit_ms` mean $= 0.48\ \mathrm{ms}$, `per_record_us` mean $= 60.0\ \mu\mathrm{s}$ (cutting per-record overhead $6.67$-fold!).
- **`quorum_3node_wal`** (8-record WAL replicated synchronously to a 3-node Raft quorum): `commit_ms` mean $= 1.50\ \mathrm{ms}$, `per_record_us` mean $= 187.5\ \mu\mathrm{s}$.

## Fully worked example

Verify five deterministic storage calculations matching Module 11 practice items:

1. **Group-commit amortized `fsync()` latency:**
   With $t_{\mathrm{sync}} = 0.400\ \mathrm{ms} = 400.0\ \mu\mathrm{s}$ and batch size $B = 16$ records:
   $$
   t_{\mathrm{rec}}(16) = \frac{400.0}{16} = 25.0\ \mu\mathrm{s}.
   $$
   (With $t_{\mathrm{sync}} = 0.600\ \mathrm{ms} = 600.0\ \mu\mathrm{s}$ and $B = 20$ records, $t_{\mathrm{rec}}(20) = 600.0 / 20 = 30.0\ \mu\mathrm{s}$.)

2. **Full data journaling Write Amplification Factor:**
   Writing a $4.00\ \mathrm{KiB}$ payload to the journal plus $1.00\ \mathrm{KiB}$ metadata plus $4.00\ \mathrm{KiB}$ checkpoint writes $9.00\ \mathrm{KiB}$ physically:
   $$
   \mathrm{WAF} = \frac{9.00}{4.00} = 2.25\text{-fold}.
   $$

3. **Industrial SSD write endurance:**
   A $120\ \mathrm{GB}$ SSD rated for $3000$ P/E cycles has $360{,}000\ \mathrm{GB}$ total write endurance. At $R_{\mathrm{log}} = 10.0\ \mathrm{MB/s} = 0.010\ \mathrm{GB/s}$ and $\mathrm{WAF} = 2.00$, physical write rate is $0.020\ \mathrm{GB/s} = 72.0\ \mathrm{GB/h}$:
   $$
   T_{\mathrm{endurance}} = \frac{360{,}000\ \mathrm{GB}}{72.0\ \mathrm{GB/h}} = 5000.0\ \mathrm{h}.
   $$

4. **Group-commit batch sweep:**
   Replicate means in Module 11's batch-scaling graph sit at $(1, 400.0)$, $(4, 100.0)$, and $(16, 25.0)\ \mu\mathrm{s}$, verifying exact $1 / B$ amortization.

5. **Crash-recovery WAL replay audit:**
   With $N_{\mathrm{comm}} = 120$ committed records (and 4 discarded uncommitted trailing records) replayed at $15.0\ \mathrm{records/ms}$:
   $$
   T_{\mathrm{recov}} = \frac{120}{15.0} = 8.00\ \mathrm{ms}.
   $$

## Regimes, failure modes, and model limitations

- **Dishonest consumer SSD write caches:** Low-cost consumer SSDs and microSD cards without Power-Loss Protection (PLP) capacitors sometimes ignore `Flush`/`fsync()` barriers to boost benchmark scores, corrupting WAL files silently on sudden power loss. Industrial telemetry nodes specify PLP-backed NVMe drives and end-to-end record checksums.
- **SSD garbage-collection tail spikes:** Even when mean `fsync()` latency is $0.40\ \mathrm{ms}$, internal NAND erase-block garbage collection periodically induces $5$–$50\ \mathrm{ms}$ tail stalls—making it mandatory to decouple `fsync()` from hard real-time control loops via a lock-free SPSC queue and dedicated logger thread.
- **Unbounded WAL growth without checkpointing:** Skipping periodic checkpoints keeps normal writes fast yet allows recovery time $T_{\mathrm{recov}}$ and disk consumption to grow unboundedly until boot timeouts expire.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures and CSV rows are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
