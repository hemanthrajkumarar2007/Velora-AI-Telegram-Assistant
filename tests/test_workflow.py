"""Automated integrity tests for the Velora AI n8n workflow export."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = ROOT / "workflow" / "velora-workflow.json"

SECRET_PATTERNS = {
    "openai_sk": re.compile(r"sk-[A-Za-z0-9]{20,}"),
    "telegram_bot_token": re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b"),
    "google_api_key": re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    "github_token": re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
}


class TestVeloraWorkflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = WORKFLOW_PATH.read_text(encoding="utf-8")
        cls.workflow = json.loads(cls.raw)
        cls.nodes = cls.workflow.get("nodes", [])
        cls.node_names = {node.get("name") for node in cls.nodes}
        cls.node_types = {node.get("type") for node in cls.nodes}

    def test_top_level_schema(self) -> None:
        for key in ("name", "nodes", "connections"):
            self.assertIn(key, self.workflow)
        self.assertGreaterEqual(len(self.nodes), 15)

    def test_required_integrations_present(self) -> None:
        expected_types = {
            "n8n-nodes-base.telegramTrigger",
            "n8n-nodes-base.telegram",
            "@n8n/n8n-nodes-langchain.agent",
            "@n8n/n8n-nodes-langchain.lmChatOpenRouter",
            "@n8n/n8n-nodes-langchain.memoryBufferWindow",
            "@n8n/n8n-nodes-langchain.openAi",
            "n8n-nodes-base.googleCalendarTool",
            "n8n-nodes-base.googleTasksTool",
            "n8n-nodes-base.gmailTool",
        }
        missing = expected_types - self.node_types
        self.assertFalse(missing, f"Missing expected node types: {missing}")

    def test_all_node_names_unique_and_non_empty(self) -> None:
        names = [n.get("name", "") for n in self.nodes]
        self.assertTrue(all(name.strip() for name in names))
        self.assertEqual(len(names), len(set(names)), "Duplicate node names detected")

    def test_all_connections_reference_existing_nodes(self) -> None:
        connections = self.workflow.get("connections", {})
        self.assertTrue(connections, "Workflow connections should not be empty")
        for src, channels in connections.items():
            self.assertIn(src, self.node_names, f"Connection source missing: {src}")
            for groups in channels.values():
                for targets in groups:
                    for edge in targets:
                        dst = edge.get("node")
                        self.assertIn(dst, self.node_names, f"Connection target missing: {dst}")

    def test_no_hardcoded_secrets(self) -> None:
        for label, pattern in SECRET_PATTERNS.items():
            self.assertIsNone(
                pattern.search(self.raw),
                f"Potential secret detected ({label}) in workflow export",
            )


if __name__ == "__main__":
    unittest.main()
