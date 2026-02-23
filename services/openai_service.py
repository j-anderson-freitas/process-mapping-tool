import os
import json
from openai import OpenAI
from .db_service import DBService

class OpenAIService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OpenAIService, cls).__new__(cls)
            cls._instance.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        return cls._instance

    def _get_process_schema(self):
        # We define the schema strictly here to ensure formatting
        return {
            "name": "process_mapping_response",
            "schema": {
                "type": "object",
                "properties": {
                    "process_title": {"type": "string", "description": "Title of the process"},
                    "lanes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "label": {"type": "string"},
                                "color_theme": {"type": "string", "enum": ["blue", "green", "orange", "purple", "red"]}
                            },
                            "required": ["id", "label", "color_theme"],
                            "additionalProperties": False
                        }
                    },
                    "nodes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "lane_id": {"type": "string"},
                                "type": {"type": "string", "enum": ["start", "end", "task", "decision"]},
                                "label": {"type": "string"},
                                "grid_column": {"type": "integer", "description": "Logical step number (1-based)."}
                            },
                            "required": ["id", "lane_id", "type", "label", "grid_column"],
                            "additionalProperties": False
                        }
                    },
                    "edges": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "from": {"type": "string"},
                                "to": {"type": "string"},
                                "label": {"type": "string", "nullable": True}
                            },
                            "required": ["from", "to", "label"],
                            "additionalProperties": False
                        }
                    }
                },
                "required": ["process_title", "lanes", "nodes", "edges"],
                "additionalProperties": False
            },
            "strict": True
        }

    def generate_diagram(self, description: str) -> dict:
        """
        Calls OpenAI to generate the BPMN structure from the text description.
        """
        prompt = f"""
        You are an expert Business Process Analyst.
        Transform the following process description into a structured BPMN-like JSON format.
        
        Rules:
        1. Identify Actors/Roles and create 'Lanes'.
        2. Identify tasks/decisions and create 'Nodes' assigned to Lanes.
        3. Determine the logical 'grid_column' (time step) for each node. Time flows from left to right (1 -> N).
        4. Decisions are diamond shapes that split flows.
        5. Return ONLY valid JSON matching the schema.
        
        Process Description:
        "{description}"
        """

        try:
            completion = self.client.chat.completions.create(
                model="gpt-4o-2024-08-06",  # Using a model that supports Structured Outputs
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that generates structured process maps."},
                    {"role": "user", "content": prompt}
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": self._get_process_schema()
                }
            )
            
            content = completion.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            print(f"OpenAI API Error: {e}")
            return None
