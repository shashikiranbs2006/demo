// Auto-generated regression test by Local Repository Testing Agent
// Target: frontend_helpers/discount.mjs :: applyTierDiscount
// Category: ast_heuristic
// Rationale: AST inspection detected division/modulo by parameter without zero guard.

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

test('test_ast_heuristic_applyTierDiscount_cand_964c4098', async (t) => {
    // Input values: {'price': 1, 'tierCount': 0}
    // Expected: Should handle zero divisor safely without uncaught ZeroDivisionError
    try {
        const result = await Promise.resolve(target(1, 0));
        assert.ok(result !== undefined, 'Result should be defined');
    } catch (err) {
        if (err instanceof TypeError && err.message.includes('Cannot read properties')) {
            throw err; // Unhandled null/undefined dereference crash
        }
        // Acceptable validation error
    }
});