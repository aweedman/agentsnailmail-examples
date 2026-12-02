#!/usr/bin/env node
import * as readline from "node:readline";
const ENDPOINT = process.env.ASM_MCP_URL || "https://api.agentsnailmail.com/mcp";
const API_KEY = process.env.ASM_API_KEY?.trim();
let sessionId;
const rl = readline.createInterface({
    input: process.stdin,
    crlfDelay: Infinity,
});
function writeStdout(payload) {
    process.stdout.write(`${JSON.stringify(payload)}\n`);
}
function writeError(id, code, message) {
    if (id === undefined || id === null)
        return;
    writeStdout({
        jsonrpc: "2.0",
        id,
        error: { code, message },
    });
}
async function forwardMessage(rawLine) {
    const trimmed = rawLine.trim();
    if (!trimmed)
        return;
    let parsed;
    try {
        parsed = JSON.parse(trimmed);
    }
    catch {
        return;
    }
    const headers = {
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
    };
    if (API_KEY) {
        headers["Authorization"] = `Bearer ${API_KEY}`;
    }
    if (sessionId) {
        headers["Mcp-Session-Id"] = sessionId;
    }
    let res;
    try {
        res = await fetch(ENDPOINT, {
            method: "POST",
            headers,
            body: trimmed,
        });
    }
    catch (err) {
        const msg = err instanceof Error ? err.message : "Network error reaching AgentSnailMail MCP";
        writeError(parsed.id, -32603, msg);
        return;
    }
    const returnedSessionId = res.headers.get("mcp-session-id");
    if (returnedSessionId) {
        sessionId = returnedSessionId;
    }
    // Notifications return 202 Accepted with no body
    if (res.status === 202) {
        return;
    }
    const contentType = res.headers.get("content-type") || "";
    const bodyText = await res.text();
    if (!res.ok) {
        writeError(parsed.id, -32000, `HTTP ${res.status} from ${ENDPOINT}: ${bodyText || res.statusText}`);
        return;
    }
    if (!bodyText.trim())
        return;
    if (contentType.includes("text/event-stream")) {
        for (const line of bodyText.split(/\r?\n/)) {
            if (line.startsWith("data:")) {
                const data = line.slice(5).trim();
                if (data && data !== "[DONE]") {
                    process.stdout.write(`${data}\n`);
                }
            }
        }
    }
    else {
        process.stdout.write(`${bodyText.trim()}\n`);
    }
}
rl.on("line", (line) => {
    void forwardMessage(line);
});
rl.on("close", () => {
    process.exit(0);
});
