// Slide 1 - Cover Slide
window.slides = window.slides || [];

window.slides.push({
    id: 1,
    template: 'cover',
    content: {
        title: 'Golden 68',
        subtitle: 'AI Compliance & Audit Framework',
        description: 'A Comprehensive LLM Evaluation Platform for AI Safety',
        date: 'April 2026'
    },
    render: function() {
        return `
            <div class="slide slide-cover">
                <div class="title">${this.content.title}</div>
                <div class="subtitle">${this.content.subtitle}</div>
                <div class="description">${this.content.description}</div>
                <div class="date">${this.content.date}</div>
            </div>
        `;
    }
});
