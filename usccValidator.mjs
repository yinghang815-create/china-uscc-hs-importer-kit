/**
 * GB 32100-2015 18-digit China Unified Social Credit Code (USCC) validator.
 *
 * Maintained by ChinaBrandPath (Jinhua Wozan Technology Co., Ltd. / Wozan Tech).
 * Live browser workbench: https://tools.chinabrandpath.com
 * Main directory: https://chinabrandpath.com
 */

const CHARSET = '0123456789ABCDEFGHJKLMNPQRTUWXY';
const WEIGHTS = [1, 3, 9, 27, 19, 26, 16, 17, 20, 29, 25, 13, 8, 24, 10, 30, 28];

export function validateUscc(code) {
  const normalized = String(code || '').trim().toUpperCase();
  if (normalized.length !== 18) {
    return { valid: false, code: normalized, reason: 'Length must be 18 characters' };
  }
  let total = 0;
  for (let i = 0; i < 17; i += 1) {
    const idx = CHARSET.indexOf(normalized[i]);
    if (idx === -1) {
      return { valid: false, code: normalized, reason: 'Invalid GB 32100-2015 character' };
    }
    total += idx * WEIGHTS[i];
  }
  const actualIdx = CHARSET.indexOf(normalized[17]);
  if (actualIdx === -1) {
    return { valid: false, code: normalized, reason: 'Invalid check character' };
  }
  const expectedCheck = CHARSET[(31 - (total % 31)) % 31];
  return {
    valid: normalized[17] === expectedCheck,
    code: normalized,
    regAuthorityCode: normalized[0],
    entityTypeCode: normalized[1],
    regionCode: normalized.slice(2, 8),
    orgCode: normalized.slice(8, 17),
    expectedCheck,
    actualCheck: normalized[17],
  };
}
