"""Decode the CTD exposure-event CSV whose header sits on line 27 under a banner.

The chemical-exposure-event export opens with 26 comment lines, then a
comma-separated header prefixed with ``# ``, then quoted rows. This adapter
skips the banner, names the columns the declarations state and reads the file as
text. A handful of rows carry unbalanced quoting in free-text fields; the reader
skips those rather than repair a value, and the loss is stated where the rows are
published. Filtering an empty identifier or joining a vocabulary is a declared
relation's job.
"""

from __future__ import annotations

from collections.abc import Sequence

from ekatlas.distribution.model.public.artifacts import CoreArtifactTypes
from ekatlas.distribution.modules.duckdb import DuckDbService
from ekatlas.distribution.modules.runtime import (
    instruction_payload,
    skipped,
    succeeded,
)
from ekatlas.distribution.service.internal import AssetTable, asset_tables
from ekatlas import GraphBlueprint
from ekatlas.kernel import (
    DisruptedExecutionContext,
    ExecutionContext,
    Instruction,
    InstructionKind,
    Output,
    PlanContext,
    Step,
    StepOutcome,
)

CTD_KIND = InstructionKind("source_relation", "ctd_exposure")

_COLUMNS = (
    ("stressor_name", "exposurestressorname"),
    ("stressor_id", "exposurestressorid"),
    ("disease_id", "diseaseid"),
    ("disease_name", "diseasename"),
    ("phenotype_id", "phenotypeid"),
    ("phenotype_name", "phenotypename"),
    ("anatomy", "anatomy"),
    ("evidence_count", "numberofstressorsamples"),
    ("number_of_receptors", "numberofreceptors"),
    ("receptors", "receptors"),
    ("receptor_notes", "receptornotes"),
    ("smoking_statuses", "smokingstatus"),
    ("age", "age"),
    ("age_units_of_measurement", "ageunitsofmeasurement"),
    ("age_qualifier", "agequalifier"),
    ("sexes", "sex"),
    ("races", "race"),
    ("methods", "methods"),
    ("detection_limit", "detectionlimit"),
    ("detection_limit_uom", "detectionlimituom"),
    ("detection_frequency", "detectionfrequency"),
    ("mediums", "medium"),
    ("exposure_marker", "exposuremarker"),
    ("exposure_marker_id", "exposuremarkerid"),
    ("assay_notes", "assaynotes"),
    ("study_countries", "studycountries"),
    ("states_or_provinces", "stateorprovince"),
    ("city_town_region_areas", "citytownregionarea"),
    ("exposure_event_notes", "exposureeventnotes"),
    ("outcome_relationships", "outcomerelationship"),
    ("exposure_outcome_notes", "exposureoutcomenotes"),
    ("references", "reference"),
    ("associated_study_titles", "associatedstudytitles"),
    ("enrollment_start_years", "enrollmentstartyear"),
    ("enrollment_end_years", "enrollmentendyear"),
    ("study_factors", "studyfactors"),
    ("source_categories", "stressorsourcecategory"),
    ("source_details", "stressorsourcedetails"),
)

_HEADER = (
    "exposurestressorname", "exposurestressorid", "stressorsourcecategory",
    "stressorsourcedetails", "numberofstressorsamples", "stressornotes",
    "numberofreceptors", "receptors", "receptornotes", "smokingstatus", "age",
    "ageunitsofmeasurement", "agequalifier", "sex", "race", "methods",
    "detectionlimit", "detectionlimituom", "detectionfrequency", "medium",
    "exposuremarker", "exposuremarkerid", "markerlevel",
    "markerunitsofmeasurement", "markermeasurementstatistic", "assaynotes",
    "studycountries", "stateorprovince", "citytownregionarea",
    "exposureeventnotes", "outcomerelationship", "diseasename", "diseaseid",
    "phenotypename", "phenotypeid", "phenotypeactiondegreetype", "anatomy",
    "exposureoutcomenotes", "reference", "associatedstudytitles",
    "enrollmentstartyear", "enrollmentendyear", "studyfactors",
)


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _location(layout, table: AssetTable) -> str:
    member = layout.members.get(table.relation_name)
    if member is None:
        return str(layout.locator)
    return f"{str(layout.locator).rstrip('/')}/{member.lstrip('/')}"


def _decode_sql(columns: frozenset[str], location: str) -> str:
    names = "[" + ", ".join(_quoted(name) for name in _HEADER) + "]"
    projection = ", ".join(
        f"{raw} AS {declared}"
        for declared, raw in _COLUMNS
        if declared in columns
    )
    return (
        f"SELECT {projection} FROM read_csv({_quoted(location)}, "
        f"header=false, skip=27, ignore_errors=true, strict_mode=false, "
        f"names={names})"
    )


class CtdPlanner:
    """Plan one decoded step per CTD exposure relation the graph reads."""

    component_id = "ctd_exposure"
    version = "1"
    runtime_fields = ()

    def plan(self, model: GraphBlueprint, context: PlanContext) -> Sequence[Step]:
        del context
        steps: list[Step] = []
        for table in asset_tables(model):
            layout = table.asset.layout
            if layout is None or layout.kind != "ctd":
                continue
            columns = frozenset(column.name for column in table.columns)
            steps.append(Step(
                component=self.component_id,
                name=f"source.{table.relation_name}",
                inputs=(),
                outputs=(Output(CoreArtifactTypes.table(table.relation_name)),),
                instruction=Instruction(CTD_KIND, {
                    "relation": table.relation,
                    "sql": _decode_sql(columns, _location(layout, table)),
                }),
            ))
        return tuple(steps)


class CtdExecutor:
    """Decode one CTD exposure table and return its reference."""

    kinds = (CTD_KIND,)
    resources = (DuckDbService,)

    def execute(
        self,
        context: ExecutionContext | DisruptedExecutionContext,
        instruction: Instruction,
    ) -> StepOutcome:
        if isinstance(context, DisruptedExecutionContext):
            return skipped(context)
        payload = instruction_payload(instruction)
        relations = context.resources.get(DuckDbService).relations
        relation = relations.view(str(payload["relation"]), str(payload["sql"]))
        return succeeded(context, relation)


__all__ = [
    "CTD_KIND",
    "CtdExecutor",
    "CtdPlanner",
]
