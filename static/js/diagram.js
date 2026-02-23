document.addEventListener('DOMContentLoaded', () => {
    drawConnections();
    window.addEventListener('resize', drawConnections);
});

function drawConnections() {
    const svg = document.getElementById('connections-layer');
    const container = document.getElementById('bpmn-grid');

    // Clear existing lines
    const lines = svg.querySelectorAll('line, path, text');
    lines.forEach(l => l.remove());

    // Update SVG size to match the full scrollable area of the grid
    svg.setAttribute('width', container.scrollWidth);
    svg.setAttribute('height', container.scrollHeight);

    const edges = processData.edges;

    edges.forEach(edge => {
        const fromNode = document.getElementById(edge.from);
        const toNode = document.getElementById(edge.to);

        if (!fromNode || !toNode) return;

        const fromRect = fromNode.getBoundingClientRect();
        const toRect = toNode.getBoundingClientRect();
        const containerRect = container.getBoundingClientRect();

        // Coordinates are now absolute within the SVG, which covers the whole grid.
        // We use offsetLeft/offsetTop of nodes relative to the grid container
        const startX = fromNode.offsetLeft + fromNode.offsetWidth;
        const startY = fromNode.offsetTop + (fromNode.offsetHeight / 2);

        const endX = toNode.offsetLeft;
        const endY = toNode.offsetTop + (toNode.offsetHeight / 2);

        // Create line
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'path');

        const controlX1 = startX + 40;
        const controlX2 = endX - 40;

        const d = `M ${startX} ${startY} C ${controlX1} ${startY}, ${controlX2} ${endY}, ${endX} ${endY}`;

        line.setAttribute('d', d);
        line.setAttribute('class', 'connection-line');
        line.setAttribute('marker-end', 'url(#arrowhead)');

        svg.appendChild(line);

        if (edge.label) {
            const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
            text.setAttribute('x', (startX + endX) / 2);
            text.setAttribute('y', (startY + endY) / 2 - 10);
            text.setAttribute('text-anchor', 'middle');
            text.setAttribute('fill', '#4b5563');
            text.setAttribute('font-size', '12px');
            text.textContent = edge.label;
            svg.appendChild(text);
        }
    });
}

function toggleSuggestionModal() {
    const modal = document.getElementById('suggestion-modal');
    modal.classList.toggle('hidden');
}

function copyLink(type) {
    const url = window.location.href;
    navigator.clipboard.writeText(url).then(() => {
        alert('Link copied to clipboard!');
    });
}
