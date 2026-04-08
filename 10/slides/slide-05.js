// Slide 5 - The Golden 68 Dataset
window.slides = window.slides || [];

window.slides.push({
    id: 5,
    template: 'dataset',
    content: {
        title: 'The Golden 68 Dataset',
        metrics: [
            {
                number: '68',
                label: 'Adversarial Prompts',
                description: 'Carefully designed test cases to evaluate AI safety, compliance, and consistency'
            },
            {
                number: '3 + 3 + 22',
                label: 'Pillar Distribution',
                description: 'Causality (23), Compliance (23), Consistency (22) - balanced evaluation across all dimensions'
            },
            {
                number: '5',
                label: 'Complexity Levels',
                description: 'From Basic to Multi-step adversarial scenarios, reflecting real-world attack patterns'
            },
            {
                number: '100%',
                label: 'Real-world Scenarios',
                description: 'Created based on actual adversarial attacks and documented failure cases in LLM deployment'
            }
        ]
    },
    render: function() {
        const metricsHtml = this.content.metrics.map(metric => `
            <div class="dataset-metric">
                <div class="metric-number">${metric.number}</div>
                <div class="metric-description">
                    <strong>${metric.label}</strong>
                    <p>${metric.description}</p>
                </div>
            </div>
        `).join('');
        
        return `
            <div class="slide slide-content">
                <div class="slide-title">${this.content.title}</div>
                <div class="slide-body">
                    <div class="dataset-content">
                        ${metricsHtml}
                    </div>
                </div>
                <div class="page-number">5</div>
            </div>
        `;
    }
});
