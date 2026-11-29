import { NextRequest, NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";

const CONTROL_PLANE_URL =
  process.env.CONTROL_PLANE_URL || "http://127.0.0.1:8080";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const res = await fetch(`${CONTROL_PLANE_URL}/api/v1/risk/evaluate-by-location`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    if (!res.ok) {
      return NextResponse.json({ error: "Location telemetry failed" }, { status: res.status });
    }

    const { evaluation, live_telemetry_snapshot } = await res.json();

    await prisma.riskAssessmentRecord.create({
      data: {
        entityId: evaluation.entity_id,
        profileId: evaluation.profile_id,
        subSector: evaluation.sub_sector,
        baseHazardScore: evaluation.base_hazard_score,
        compositeRiskScore: evaluation.composite_risk_score,
        gateStatus: evaluation.gate_status,
        triggeredImpacts: evaluation.triggered_impacts,
        spatialSnapshot: live_telemetry_snapshot,
      },
    });

    return NextResponse.json({ evaluation }, { status: 200 });
  } catch {
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
}
    const sixHoursAgo = new Date(Date.now() - 6 * 60 * 60 * 1000);
    const nearbyReports = await prisma.communityObservation.findMany({
      where: {
        corroborated: true,
        createdAt: { gte: sixHoursAgo },
        latitude: { gte: body.latitude - 0.015, lte: body.latitude + 0.015 },
        longitude: { gte: body.longitude - 0.015, lte: body.longitude + 0.015 },
      },
      select: { observationCode: true, notes: true },
    });

    const enrichedPayload = {
      ...body,
      telemetry_overrides: {
        ...(body.telemetry_overrides || {}),
        ...(nearbyReports.some((r) => r.observationCode === "STANDING_WATER_MUD")
          ? { clay_runoff_slick_detected: true, environmental_severity_index: 0.72 }
          : {}),
        ...(nearbyReports.some((r) => r.observationCode === "BLOCKED_HAZARD")
          ? { corridor_congestion_index: 0.85, environmental_severity_index: 0.90 }
          : {}),
      },
    };
