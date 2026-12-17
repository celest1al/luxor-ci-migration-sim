export function formatMoney(cents, currency = "USD") {
  if (!Number.isInteger(cents)) {
    throw new TypeError("cents must be an integer");
  }
  const sign = cents < 0 ? "-" : "";
  const abs = Math.abs(cents);
  const dollars = Math.floor(abs / 100);
  const rem = String(abs % 100).padStart(2, "0");
  return `${sign}${currency} ${dollars}.${rem}`;
}

export function sumCents(items) {
  return items.reduce((acc, n) => acc + n, 0);
}
