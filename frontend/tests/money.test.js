import { describe, expect, it } from "vitest";
import { formatMoney, sumCents } from "../src/money.js";

describe("formatMoney", () => {
  it("formats positive cents", () => {
    expect(formatMoney(1250)).toBe("USD 12.50");
  });
  it("formats negative cents", () => {
    expect(formatMoney(-50)).toBe("-USD 0.50");
  });
  it("rejects non-integer cents", () => {
    expect(() => formatMoney(1.5)).toThrow(TypeError);
  });
});

describe("sumCents", () => {
  it("sums line items", () => {
    expect(sumCents([100, 250, 50])).toBe(400);
  });
});
