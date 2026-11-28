import { describe, expect, it } from "vitest";
import { price, signed, points, money, percent, tone } from "./formatTrade";

describe("price", () => {
  it("formats positive numbers in Indian numbering system with 2 decimals", () => {
    expect(price(123456.5)).toBe("1,23,456.50");
    expect(price(1000)).toBe("1,000.00");
  });

  it("formats zero with 2 decimals", () => {
    expect(price(0)).toBe("0.00");
  });

  it("formats negative numbers", () => {
    expect(price(-1234.5)).toBe("-1,234.50");
  });
});

describe("signed", () => {
  it("prefixes positive numbers with +", () => {
    expect(signed(12.5)).toBe("+12.50");
  });

  it("prefixes negative numbers with -", () => {
    expect(signed(-3.0)).toBe("-3.00");
  });

  it("formats zero without sign", () => {
    expect(signed(0)).toBe("0.00");
  });
});

describe("points", () => {
  it("formats positive points with + suffix", () => {
    expect(points(12.5)).toBe("+12.50 pts");
  });

  it("formats negative points with - suffix", () => {
    expect(points(-3.0)).toBe("-3.00 pts");
  });

  it("formats zero points without sign", () => {
    expect(points(0)).toBe("0.00 pts");
  });
});

describe("money", () => {
  it("formats positive money with ₹ and + prefix", () => {
    expect(money(1500)).toBe("+₹1,500.00");
  });

  it("formats negative money with ₹ and - prefix", () => {
    expect(money(-1500)).toBe("-₹1,500.00");
  });

  it("formats zero money with ₹ without sign", () => {
    expect(money(0)).toBe("₹0.00");
  });
});

describe("percent", () => {
  it("formats positive percentage with + suffix", () => {
    expect(percent(1.234)).toBe("+1.23%");
  });

  it("formats negative percentage with - suffix", () => {
    expect(percent(-1.234)).toBe("-1.23%");
  });

  it("formats zero percentage without sign", () => {
    expect(percent(0)).toBe("0.00%");
  });
});

describe("tone", () => {
  it("returns emerald for positive numbers", () => {
    expect(tone(5, false)).toBe("text-emerald-600");
    expect(tone(0.01, false)).toBe("text-emerald-600");
  });

  it("returns red for negative numbers", () => {
    expect(tone(-5, false)).toBe("text-red-600");
    expect(tone(-0.01, false)).toBe("text-red-600");
  });

  it("returns slate grey for zero", () => {
    expect(tone(0, false)).toBe("text-slate-500");
  });

  it("returns emerald for positive numbers with dark mode", () => {
    expect(tone(5, true)).toBe("text-emerald-400");
  });

  it("returns red for negative numbers with dark mode", () => {
    expect(tone(-5, true)).toBe("text-red-400");
  });

  it("returns slate grey for zero with dark mode", () => {
    expect(tone(0, true)).toBe("text-slate-400");
  });
});