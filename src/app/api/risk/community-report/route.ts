import { NextRequest, NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const { latitude, longitude, observation_code, notes, observer_alias } = body;

    if (latitude === undefined || longitudinal=== undefined || !observation_code) {
      return NextResponse.json(
        { error: "Missing latitude, longitude, or observation_code" },
        { status: 400 }
      );
    }

    const sixHoursAgo = new Date(Date.now() - 6 * 60 * 60 * 1000);

    // Check for nearby matching reports (~1 mile bounding box)
    const nearbyMatch = await prisma.communityObservation.findFirst({
      where: {
        observationCode: observation_code,
        createdAt: { gte: sixHoursAgo },
        latitude: { gte: latitude - 0.015, lte: latitude + 0.015 },
        longitude: { gte: longitude - 0.015, lte: longitude + 0.015 },
      },
    });

    const saved = await prisma.communityObservation.create({
      data: {
        observerAlias: observer_alias || "Community Scout",
        latitude,
        longitude,
        observationCode: observation_code,
        notes: notes || null,
        corroborated: Boolean(nearbyMatch),
      },
    });

    return NextResponse.json(
      {
        id: saved.id,
        corroborated: saved.corroborated,
        message: saved.corroborated
          ? "Verified! Matches another nearby neighbor report and boosts corridor telemetry."
          : "Logged! Thank you for helping keep your neighborhood corridor updated.",
      },
      { status: 200 }
    );
  } catch {
    return NextResponse.json(
      { error: "Unable to submit community report" },
      { status: 500 }
    );
}
}
