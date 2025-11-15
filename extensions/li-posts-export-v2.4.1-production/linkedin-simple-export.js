// Simple LinkedIn Posts Export Script
// Copy and paste this into your browser console on LinkedIn

// Step 1: Go to your LinkedIn profile activity page
// Step 2: Scroll down to load all your posts
// Step 3: Open browser console (F12)
// Step 4: Paste and run this script

let posts = [];

// Find all post elements
const postElements = document.querySelectorAll('#main .occludable-update.ember-view, .feed-shared-update-v2');

console.log(`Found ${postElements.length} posts`);

// Extract data from each post
postElements.forEach((post, index) => {
    try {
        // Get post URN (unique ID)
        const urnElement = post.querySelector('[data-urn]');
        if (!urnElement) return;
        
        const urn = urnElement.dataset.urn;
        const url = `https://www.linkedin.com/feed/update/${urn}/`;
        
        // Get post date
        const dateElement = post.querySelector('span.feed-shared-actor__sub-description span.visually-hidden');
        const date = dateElement ? dateElement.textContent.trim() : 'Unknown';
        
        // Get post text
        const textElement = post.querySelector('div.feed-shared-update-v2__description-wrapper span[dir]');
        const text = textElement ? textElement.textContent.trim() : '';
        
        // Get engagement numbers
        const getNumber = (selector) => {
            const el = post.querySelector(selector);
            if (!el) return 0;
            const text = el.textContent.trim();
            const match = text.match(/[\d,]+/);
            return match ? parseInt(match[0].replace(/,/g, '')) : 0;
        };
        
        const reactions = getNumber('.social-details-social-counts__reactions-count');
        const comments = getNumber('.social-details-social-counts__comments');
        const views = getNumber('.analytics-entry-point strong');
        
        // Get article link if present
        const linkElement = post.querySelector('.feed-shared-article__link-container > a');
        const articleLink = linkElement ? linkElement.getAttribute('href') : '';
        
        posts.push({
            url: url,
            date: date,
            text: text,
            reactions: reactions,
            comments: comments,
            views: views,
            articleLink: articleLink
        });
        
        console.log(`Processed post ${index + 1}: "${text.substring(0, 50)}..."`);
        
    } catch (error) {
        console.error(`Error processing post ${index + 1}:`, error);
    }
});

// Show summary
console.log(`\n📊 EXPORT COMPLETE!`);
console.log(`📝 Total Posts: ${posts.length}`);
console.log(`❤️ Total Reactions: ${posts.reduce((sum, p) => sum + p.reactions, 0).toLocaleString()}`);
console.log(`💬 Total Comments: ${posts.reduce((sum, p) => sum + p.comments, 0).toLocaleString()}`);
console.log(`👀 Total Views: ${posts.reduce((sum, p) => sum + p.views, 0).toLocaleString()}`);

// Copy to clipboard
copy(posts);
console.log('📋 Data copied to clipboard!');

// Download as JSON
const jsonString = JSON.stringify(posts, null, 2);
const blob = new Blob([jsonString], { type: 'application/json' });
const url = URL.createObjectURL(blob);
const a = document.createElement('a');
a.href = url;
a.download = 'linkedin-posts-export.json';
document.body.appendChild(a);
a.click();
document.body.removeChild(a);
URL.revokeObjectURL(url);

console.log('💾 JSON file downloaded!');
console.log('🎉 Export completed successfully!');
