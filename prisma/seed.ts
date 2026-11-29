import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

async function main() {
  console.log('Seeding GoodLife Gateway Fabric™ Learning Lab curricula...')
  // Add Prisma model upserts for curricula and initial RBAC roles here
}

main()
  .catch((e) => {
    console.error(e)
    process.exit(1)
  })
  .finally(async () => {
    await prisma.$disconnect()
 })
// Seed sample Multi-Sector Spatial Risk Assessments
const sampleRiskRecords = [
  {
    entityId: "AUTO-SOWEGA-104",
    profileId: "transit_mobility",
    subSector: "auto",
    baseHazardScore: 0.42,
    compositeRiskScore: 0.82,
    gateStatus: "HOLD_REVIEW",
    triggeredImpacts: [
      {
        code: "AUTO_SUBSURFACE_WASHOUT",
        issue: "Elevated risk of culvert collapse or sub-surface roadbed washout",
        severity_weight: 0.25,
        recommended_action:
          "Reroute corridor transit; flag undercarriage and suspension inspection",
      },
      {
        code: "AUTO_SURFACE_CONTAMINATION",
        issue: "Agricultural silt or chemical runoff reducing tire friction coefficient",
        severity_weight: 0.15,
        recommended_action:
          "Apply wet-braking distance multiplier to corridor risk score",
      },
    ],
    spatialSnapshot: {
      corridor_congestion_index: 0.55,
      environmental_severity_index: 0.65,
      rainfall_24h_inches: 3.8,
      soil_saturation_pct: 89.0,
      ag_runoff_alert: true,
    },
  },
  {
    entityId: "LOAN-FLINT-412",
    profileId: "sowega_regional_overlay",
    subSector: "bank_ag_loan",
    baseHazardScore: 0.49,
    compositeRiskScore: 0.75,
    gateStatus: "HOLD_REVIEW",
    triggeredImpacts: [
      {
        code: "FLINT_BASIN_BACKWATER_SURGE",
        issue:
          "Flint River tributary backwater flooding encroaching on low-lying parcels and docks",
        severity_weight: 0.26,
        recommended_action:
          "Trigger flood-gate verification and suspend non-essential riverine marine transit",
      },
    ],
    spatialSnapshot: {
      flint_river_stage_ft: 25.5,
      floridan_aquifer_drawdown_pct: 66.0,
    },
  },
  {
    entityId: "EVENT-RODEO-019",
    profileId: "live_events_ag",
    subSector: "rodeo",
    baseHazardScore: 0.48,
    compositeRiskScore: 0.48,
    gateStatus: "CLEAR",
    triggeredImpacts: [],
    spatialSnapshot: {
      wet_bulb_globe_temp_f: 74.0,
      soil_saturation_pct: 55.0,
      emergency_lane_clearance_pct: 96.0,
    },
  },
];

for (const record of sampleRiskRecords) {
  await prisma.riskAssessmentRecord.create({
    data: record,
  });
}

console.log(`Seeded ${sampleRiskRecords.length} multi-sector risk assessment records.`);
