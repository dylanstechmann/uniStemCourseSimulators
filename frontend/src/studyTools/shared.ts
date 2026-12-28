import { studyToolCatalog } from "../studyToolCatalog";
import type {
  StudyToolCategory,
  StudyToolId,
  StudyToolMeta,
} from "../studyToolCatalog";
import type { StudyToolCurve } from "../studyToolCurves/shared";
import { STUDY_TOOL_EQUATIONS } from "../studyToolSearchIndex";

export type StudyToolField = {
  id: string;
  label: string;
  initial: string;
  minimum?: number;
  exclusiveMinimum?: boolean;
  maximum?: number;
};

export type StudyToolControl = {
  id: string;
  label: string;
  initial: string;
  options: {
    value: string;
    label: string;
    resultNote: string;
  }[];
};

export type StudyToolSpec = {
  id: StudyToolId;
  equationTex: string;
  assumptions: string;
  fields: StudyToolField[];
  controls?: StudyToolControl[];
};

export type StudyTool = StudyToolMeta &
  Omit<StudyToolSpec, "id"> & {
    equation: string;
  };

export type StudyToolResult = {
  label: string;
  value: number;
  unit: string;
}[];

export type StudyToolCategoryModule = {
  category: StudyToolCategory;
  specs: StudyTool[];
  calculate: (
    tool: StudyTool,
    input: Record<string, string>,
  ) => StudyToolResult;
  buildCurve: (
    tool: StudyTool,
    input: Record<string, string>,
  ) => StudyToolCurve | null;
};

export function hydrateCategoryTools(
  category: StudyToolCategory,
  specs: readonly StudyToolSpec[],
): StudyTool[] {
  const metaById = new Map<StudyToolId, StudyToolMeta>(
    studyToolCatalog
      .filter((meta) => meta.category === category)
      .map((meta) => [meta.id, meta]),
  );
  return specs.map((spec) => {
    const meta = metaById.get(spec.id);
    if (!meta) {
      throw new Error(
        `Missing studyToolCatalog metadata for tool "${spec.id}" in category "${category}".`,
      );
    }
    const equation = STUDY_TOOL_EQUATIONS[spec.id];
    if (!equation) {
      throw new Error(
        `Missing STUDY_TOOL_EQUATIONS entry for tool "${spec.id}" in category "${category}".`,
      );
    }
    return {
      ...meta,
      equation,
      equationTex: spec.equationTex,
      assumptions: spec.assumptions,
      fields: spec.fields,
      ...(spec.controls ? { controls: spec.controls } : {}),
    };
  });
}

export function parseStudyToolInput(
  tool: StudyTool,
  input: Record<string, string>,
): Record<string, number> {
  const values: Record<string, number> = {};
  for (const field of tool.fields) {
    const raw = input[field.id]?.trim();
    const value = Number(raw);
    if (!raw || !Number.isFinite(value)) {
      throw new Error(`Enter a finite number for ${field.label}.`);
    }
    if (
      field.minimum !== undefined &&
      (field.exclusiveMinimum ? value <= field.minimum : value < field.minimum)
    ) {
      throw new Error(
        `${field.label} must be ${field.exclusiveMinimum ? "greater than" : "at least"} ${field.minimum}.`,
      );
    }
    if (field.maximum !== undefined && value > field.maximum) {
      throw new Error(`${field.label} must be at most ${field.maximum}.`);
    }
    values[field.id] = value;
  }
  return values;
}

export function assertFiniteStudyToolResult(
  result: StudyToolResult,
): StudyToolResult {
  if (result.some((item) => !Number.isFinite(item.value))) {
    throw new Error(
      "These inputs exceed the calculator’s numeric range. Use smaller values.",
    );
  }
  return result;
}

export function posField(
  id: string,
  label: string,
  initial: string,
  maximum?: number,
): StudyToolField {
  return maximum === undefined
    ? { id, label, initial, minimum: 0, exclusiveMinimum: true }
    : { id, label, initial, minimum: 0, exclusiveMinimum: true, maximum };
}

export function nonNegField(
  id: string,
  label: string,
  initial: string,
  maximum?: number,
): StudyToolField {
  return maximum === undefined
    ? { id, label, initial, minimum: 0 }
    : { id, label, initial, minimum: 0, maximum };
}

export function boundedField(
  id: string,
  label: string,
  initial: string,
  minimum: number,
  maximum?: number,
): StudyToolField {
  return maximum === undefined
    ? { id, label, initial, minimum }
    : { id, label, initial, minimum, maximum };
}

export function numField(
  id: string,
  label: string,
  initial: string,
): StudyToolField {
  return { id, label, initial };
}

export function resultRow(
  label: string,
  value: number,
  unit = "",
): StudyToolResult[number] {
  return { label, value, unit };
}
