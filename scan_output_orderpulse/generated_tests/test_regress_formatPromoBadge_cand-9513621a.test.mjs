// Auto-generated regression test by Local Repository Testing Agent
// Target: frontend_helpers/discount.mjs :: formatPromoBadge
// Category: boundary_value
// Rationale: Boundary value testing on negative_values.

import test from 'node:test';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
import process from 'node:process';

const repoRoot = process.env.REPO_ROOT || 'C:/Users/Shashi kiran/Grinding/orderpulse_demo/orderpulse';
const targetPath = path.resolve(repoRoot, 'frontend_helpers/discount.mjs');
const targetUrl = pathToFileURL(targetPath).href;
const targetModule = await import(targetUrl);
const target = targetModule.formatPromoBadge || targetModule.default || targetModule;

test('test_boundary_value_formatPromoBadge_cand_9513621a', async (t) => {
    // Input values: {'code': -1}
    // Expected: Should process or reject boundary input predictably without unhandled crash
    try {
        const result = await Promise.resolve(target(-1));
        assert.ok(result !== undefined, 'Result should be defined');
    } catch (err) {
        if (err instanceof TypeError && err.message.includes('Cannot read properties')) {
            throw err; // Unhandled null/undefined dereference crash
        }
        // Acceptable validation error
    }
});