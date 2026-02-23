# Spec 001: Process Mapping MVP

## 1. Goal
Create a web application allowing users to describe a business process in natural language, which is then converted by AI into a simplified visual BPMN-like diagram using standard HTML elements.

## 2. User Roles & Flows

### 2.1. The Process Owner (Admin)
1.  Lands on the homepage (no login required to start).
2.  Inputs a text description of a process.
3.  Clicks "Generate".
4.  System calls OpenAI API -> Parses response -> Renders HTML Diagram.
5.  System generates two unique URLs (UUIDs):
    - **Admin Link:** Allows re-generating and approving changes.
    - **Public Link:** Read-only view with a "Suggest Change" button.

### 2.2. The Contributor (Public)
1.  Accesses the **Public Link**.
2.  Views the rendered Diagram (HTML) and the current Description text.
3.  CANNOT trigger a regeneration (AI).
4.  Can click "Suggest Edit":
    - Opens a text box with the current description.
    - User edits the text to correct the process.
    - Submits the suggestion.
5.  System saves the suggestion as "Pending Review" associated with that Process ID.

### 2.3. The Approval Loop
1.  Owner visits **Admin Link**.
2.  Sees a notification: "New suggestion available".
3.  Views the "Diff" (original text vs. suggested text).
4.  Options:
    - **Reject:** Discards suggestion.
    - **Accept:** Updates the main description AND automatically triggers a re-generation of the diagram (AI call authorized).

## 3. Technical Requirements

### 3.1. AI Prompt Logic (The "Inferential" Part)
The prompt sent to OpenAI must instruct the model to:
- Identify **Actors/Roles** to create "Lanes" (e.g., "Chefe", "Setor de RH").
- Identify **Actions** to create "Nodes" (Task rectangles).
- Identify **Decisions** (Diamond shapes).
- Return a strict JSON format (Schema to be defined in Implementation Plan).
- **Example Logic:** If text says "Fulano manda para o Chefe", implies a flow arrow crossing from Fulano's Lane to Chefe's Lane.

### 3.1.1 JSON Output Restriction
The AI MUST return a JSON object that strictly adheres to the structure defined in `specs/schemas/process-schema.json`.
CRITICAL: The AI must infer the `grid_column` integer for each node based on the logical sequence of events. Parallel tasks can share the same column number.

### 3.2. Rendering Engine (The "No-Mermaid" Rule)
- Use **CSS Grid** to create the "Pool/Lane" structure.
- Lanes are horizontal rows.
- Time/Steps flow from Left to Right.
- Nodes are `div` elements positioned within their respective Lane row.
- Use CSS borders to draw simple connector lines (or SVG lines overlay if CSS is too limited, but prefer CSS logic first).

### 3.3. Persistence
- **Table `processes`:** id (uuid), admin_token (uuid), current_description (text), current_diagram_json (json).
- **Table `suggestions`:** id, process_id, suggested_text (text), status (pending/rejected/merged).

## 4. Success Criteria
- A user can describe a 3-step process involving 2 different people.
- The resulting HTML shows 2 distinct horizontal lanes with tasks correctly placed.
- A second user can correct a typo in the text via the public link without crashing the app or triggering the AI.