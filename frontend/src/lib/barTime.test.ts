import { describe, expect, it } from "vitest";
import { barKey, toChartTime } from "./barTime";

describe("barKey", () => {
  it("returns date-only key for YYYY-MM-DD input", () => {
    expect(barKey("2026-11-13")).toBe("2026-11-13");
  });

  it("collapses 00:00:00 to date-only key", () => {
    expect(barKey("2026-11-13T00:00:00")).toBe("2026-11-13");
  });

  it("keeps full timestamp for intraday bars", () => {
    expect(barKey("2026-11-13T09:15:00")).toBe("2026-11-13 09:15:00");
  });

  it("drops timezone suffix, keeps timestamp", () => {
    expect(barKey("2026-11-13 09:15:00+05:30")).toBe("2026-11-13 09:15:00");
  });
});

describe("toChartTime", () => {
  it("returns date string for daily bars", () => {
    expect(toChartTime("2026-11-13")).toBe("2026-11-13");
  });

  it("converts intraday key to UTC seconds", () => {
    expect(toChartTime("2026-11-13 09:15:00")).toBeCloseTo(
      Date.parse("2026-11-13T09:15:00Z") / 1000
    );
  });
});