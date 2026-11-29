import { NextRequest, NextResponse } from "next/server";
import { prisma } from "@/lib/prisma"; // Adjust import path if prisma.ts is at root

const CONTROL_PLANE_URL =
  process.env.CONTROL_PLANE_URL || "http://127.0.0.1:8080";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const { entity_id, profile_id, sub_sector, spatial_telemetry } = body;

    if (!entity_id || !profile_id || !sub_sector || !spatial_telemetry) {
      return NextResponse.json(
        { error: "Missing required fields: entity_id, profile_id, sub_sector, spatial_telemetry" },
        { status: 400 }
      );
    }

    // 1. Forward spatial telemetry to Python Autonomous Control Plane
    const engineRes = await fetch(`${CONTROL_PLANE_URL}/api/v1/risk/evaluate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        entity_id,
        profile_id,
        sub_sector,
        spatial_telemetry,
      }),
    });

    if (!engineRes.ok) {
      const errorDetail = await engineRes.text();
      return NextResponse.json(
        { error: "Control plane evaluation failed", detail: errorDetail },
        { status: engineRes.status }
      );
    }

    const evaluation = await engineRes.json();

    // 2. Persist immutable audit record in PostgreSQL via Prisma
    const savedRecord = await prisma.riskAssessmentRecord.create({
      data: {
        entityId: evaluation.entity_id,
        profileId: evaluation.profile_id,
        subSector: evaluation.sub_sector,
        baseHazardScore: evaluation.base_hazard_score,
        compositeRiskScore: evaluation.composite_risk_score,
        gateStatus: evaluation.gate_status,
        triggeredImpacts: evaluation.triggered_impacts,
        spatialSnapshot: spatial_telemetry,
      },
    });

    return NextResponse.json(
      {
        record_id: savedRecord.id,
        evaluation,
      },
      { status: 200 }
    );
  } catch (err: unknown) {
    console.error("[RiskEvaluateAPI] Error:", err);
    return NextResponse.json(
      { error: "Internal server error during spatial risk evaluation" },
      { status: 500 }
    );
  }
}
