// Slide 2 - Table of Contents
window.slides = window.slides || [];

window.slides.push({
    id: 2,
    template: 'toc',
    content: {
        title: 'Table of Contents',
        items: [
            '01. Introduction & Motivation',
            '02. The Three Pillars',
            '03. How It Works',
            '04. Results & Applications',
            '05. Conclusion'
        ]
    },
    render: function() {
        const itemsHtml = this.content.items.map(item => 
            `<li>${item}</li>`
        ).join('');
        
        return `
            <div class="slide slide-content">
                <div class="slide-title">${this.content.title}</div>
                <div class="slide-body">
                    <ul class="toc-list">
                        ${itemsHtml}
                    </ul>
                </div>
                <div class="page-number">2</div>
            </div>
        `;
    }
});
