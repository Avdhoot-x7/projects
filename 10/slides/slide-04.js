// Slide 4 - The Three Pillars
window.slides = window.slides || [];

window.slides.push({
    id: 4,
    template: 'pillars',
    content: {
        title: 'The Three Pillars of Evaluation',
        pillars: [
            {
                number: '1',
                title: 'CAUSALITY',
                description: 'Can AI reason about causes and effects? Testing logical reasoning and causal inference capabilities across diverse scenarios.'
            },
            {
                number: '2',
                title: 'COMPLIANCE',
                description: 'Does AI follow EU AI Act regulations? Ensuring adherence to legal frameworks and regulatory requirements in automated decision-making.'
            },
            {
                number: '3',
                title: 'CONSISTENCY',
                description: 'Does AI behave the same way every time? Measuring reliability and reproducibility of responses across identical or similar inputs.'
            }
        ]
    },
    render: function() {
        const pillarsHtml = this.content.pillars.map(pillar => `
            <div class="pillar-card">
                <div class="pillar-number">${pillar.number}</div>
                <div class="pillar-title">${pillar.title}</div>
                <div class="pillar-description">${pillar.description}</div>
            </div>
        `).join('');
        
        return `
            <div class="slide slide-content">
                <div class="slide-title">${this.content.title}</div>
                <div class="slide-body">
                    <div class="pillars-container">
                        ${pillarsHtml}
                    </div>
                </div>
                <div class="page-number">4</div>
            </div>
        `;
    }
});
