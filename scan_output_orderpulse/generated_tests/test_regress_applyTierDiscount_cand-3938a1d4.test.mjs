// Auto-generated regression test by Local Repository Testing Agent
// Target: frontend_helpers/discount.mjs :: applyTierDiscount
// Category: contract_violation
// Rationale: Docstring explicitly specifies: @throws {Error} if tierCount is zero

import test from 'node:test';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
import process from 'node:process';

const repoRoot = process.env.REPO_ROOT || 'C:/Users/Shashi kiran/Grinding/orderpulse_demo/orderpulse';
const targetPath = path.resolve(repoRoot, 'frontend_helpers/discount.mjs');
const targetUrl = pathToFileURL(targetPath).href;
const targetModule = await import(targetUrl);
const target = targetModule.applyTierDiscount || targetModule.default || targetModule;

test('test_contract_violation_applyTierDiscount_cand_3938a1d4', async (t) => {
    // Documented contract test: Should raise Error as documented: @throws {Error} if tierCount is zero
    let threw = false;
    try {
        await Promise.resolve(target(1, 0));
    } catch (err) {
        threw = true;
    }
    assert.ok(threw, 'Expected function to throw as documented');
});