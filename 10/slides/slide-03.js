// Slide 3 - Problem: Why Do We Need This?
window.slides = window.slides || [];

window.slides.push({
    id: 3,
    template: 'problem',
    content: {
        title: 'The Problem: Why Do We Need This?',
        sections: [
            {
                heading: 'Critical Deployment Contexts',
                items: [
                    'LLMs deployed in healthcare, law, finance - critical decisions',
                    'Real-world impact on vulnerable populations'
                ]
            },
            {
                heading: 'Current Evaluation Gaps',
                items: [
                    'Focus only on accuracy, not safety',
                    'No regulatory compliance checking',
                    'No standardized adversarial testing'
                ]
            },
            {
                heading: 'Risk Assessment',
                items: [
                    'AI safety failures can cause real harm',
                    'Regulatory pressure: EU AI Act, FDA oversight',
                    'Need for transparent, measurable evaluation'
                ]
            }
        ]
    },
    render: function() {
        const sectionsHtml = this.content.sections.map(section => {
            const itemsHtml = section.items.map(item => 
                `<li>${item}</li>`
            ).join('');
            return `
                <div class="problem-section">
                    <h3>${section.heading}</h3>
                    <ul>${itemsHtml}</ul>
                </div>
            `;
        }).join('');
        
        return `
            <div class="slide slide-content">
                <div class="slide-title">${this.content.title}</div>
                <div class="slide-body">
                    <div class="problem-content">
                        ${sectionsHtml}
                        <div class="gap-diagram">
                            ⚠ Gap in Current AI Evaluation: Safety ≠ Compliance ≠ Consistency
                        </div>
                    </div>
                </div>
                <div class="page-number">3</div>
            </div>
        `;
    }
});
