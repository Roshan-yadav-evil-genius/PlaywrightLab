// LinkedIn Posts Export Script
// Run this script in the browser console on LinkedIn to export your posts

(function() {
    'use strict';
    
    console.log('🚀 LinkedIn Posts Export Script Started...');
    
    // Function to extract post data
    function extractPostData() {
        console.log('📊 Extracting post data...');
        
        // Wait for posts to load
        const posts = document.querySelectorAll('#main .occludable-update.ember-view, .feed-shared-update-v2, .update-components-update-v2');
        
        if (posts.length === 0) {
            console.log('❌ No posts found. Make sure you are on your LinkedIn profile activity page and have scrolled to load posts.');
            return [];
        }
        
        console.log(`📝 Found ${posts.length} posts to process...`);
        
        const extractedData = [];
        
        posts.forEach((post, index) => {
            try {
                // Extract URN (unique identifier)
                const urnElement = post.querySelector('[data-urn]');
                const urn = urnElement ? urnElement.dataset.urn : null;
                
                if (!urn) {
                    console.log(`⚠️ Skipping post ${index + 1} - no URN found`);
                    return;
                }
                
                // Create post URL
                const postUrl = `https://www.linkedin.com/feed/update/${urn}/`;
                
                // Extract date
                const dateElement = post.querySelector('span.feed-shared-actor__sub-description span.visually-hidden, .feed-shared-actor__sub-description time');
                const date = dateElement ? dateElement.textContent.trim() : 'Unknown date';
                
                // Extract post text content
                const textElement = post.querySelector('div.feed-shared-update-v2__description-wrapper span[dir], .feed-shared-text, .update-components-update-v2__description');
                const text = textElement ? textElement.textContent.trim() : '';
                
                // Helper function to extract numbers from text
                const extractNumber = (element) => {
                    if (!element) return 0;
                    const text = element.textContent.trim();
                    const match = text.match(/[\d,]+/);
                    return match ? parseInt(match[0].replace(/,/g, '')) : 0;
                };
                
                // Extract engagement metrics
                const reactions = extractNumber(post.querySelector('.social-details-social-counts__reactions-count, .social-counts-reactions__count'));
                const comments = extractNumber(post.querySelector('.social-details-social-counts__comments, .social-counts-comments__count'));
                const shares = extractNumber(post.querySelector('.social-details-social-counts__shares, .social-counts-shares__count'));
                
                // Extract views (if available)
                const viewsElement = post.querySelector('.analytics-entry-point strong, .social-counts-views__count');
                const views = extractNumber(viewsElement);
                
                // Extract any linked article
                const linkElement = post.querySelector('.feed-shared-article__link-container > a, .update-components-article__link');
                const articleLink = linkElement ? linkElement.getAttribute('href') : '';
                
                // Extract author name
                const authorElement = post.querySelector('.feed-shared-actor__name, .update-components-actor__name');
                const author = authorElement ? authorElement.textContent.trim() : 'Unknown author';
                
                // Extract post type
                let postType = 'text';
                if (post.querySelector('.feed-shared-article__link-container')) postType = 'article';
                else if (post.querySelector('.feed-shared-image, .update-components-image')) postType = 'image';
                else if (post.querySelector('.feed-shared-video, .update-components-video')) postType = 'video';
                else if (post.querySelector('.feed-shared-poll, .update-components-poll')) postType = 'poll';
                
                const postData = {
                    id: urn,
                    url: postUrl,
                    author: author,
                    date: date,
                    text: text,
                    type: postType,
                    reactions: reactions,
                    comments: comments,
                    shares: shares,
                    views: views,
                    articleLink: articleLink,
                    extractedAt: new Date().toISOString()
                };
                
                extractedData.push(postData);
                console.log(`✅ Processed post ${index + 1}: "${text.substring(0, 50)}..."`);
                
            } catch (error) {
                console.error(`❌ Error processing post ${index + 1}:`, error);
            }
        });
        
        return extractedData;
    }
    
    // Function to download data as JSON
    function downloadJSON(data, filename = 'linkedin-posts-export.json') {
        const jsonString = JSON.stringify(data, null, 2);
        const blob = new Blob([jsonString], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
        
        console.log(`💾 Downloaded ${data.length} posts to ${filename}`);
    }
    
    // Function to copy data to clipboard
    function copyToClipboard(data) {
        const jsonString = JSON.stringify(data, null, 2);
        navigator.clipboard.writeText(jsonString).then(() => {
            console.log('📋 Data copied to clipboard!');
        }).catch(err => {
            console.error('❌ Failed to copy to clipboard:', err);
        });
    }
    
    // Function to display summary
    function displaySummary(data) {
        const totalPosts = data.length;
        const totalReactions = data.reduce((sum, post) => sum + post.reactions, 0);
        const totalComments = data.reduce((sum, post) => sum + post.comments, 0);
        const totalShares = data.reduce((sum, post) => sum + post.shares, 0);
        const totalViews = data.reduce((sum, post) => sum + post.views, 0);
        
        console.log('\n📊 EXPORT SUMMARY:');
        console.log('==================');
        console.log(`📝 Total Posts: ${totalPosts}`);
        console.log(`❤️ Total Reactions: ${totalReactions.toLocaleString()}`);
        console.log(`💬 Total Comments: ${totalComments.toLocaleString()}`);
        console.log(`🔄 Total Shares: ${totalShares.toLocaleString()}`);
        console.log(`👀 Total Views: ${totalViews.toLocaleString()}`);
        console.log('==================\n');
    }
    
    // Main execution
    function runExport() {
        console.log('🔍 Starting LinkedIn posts extraction...');
        
        // Check if we're on LinkedIn
        if (!window.location.hostname.includes('linkedin.com')) {
            console.error('❌ This script must be run on LinkedIn.com');
            return;
        }
        
        // Extract the data
        const postsData = extractPostData();
        
        if (postsData.length === 0) {
            console.log('❌ No posts found. Please make sure you are on your LinkedIn profile activity page.');
            return;
        }
        
        // Display summary
        displaySummary(postsData);
        
        // Copy to clipboard
        copyToClipboard(postsData);
        
        // Download as JSON file
        const timestamp = new Date().toISOString().split('T')[0];
        downloadJSON(postsData, `linkedin-posts-export-${timestamp}.json`);
        
        console.log('🎉 Export completed successfully!');
        console.log('📋 Data has been copied to your clipboard');
        console.log('💾 JSON file has been downloaded');
        
        return postsData;
    }
    
    // Run the export
    const result = runExport();
    
    // Make functions available globally for manual use
    window.linkedinExport = {
        extract: extractPostData,
        download: downloadJSON,
        copy: copyToClipboard,
        summary: displaySummary,
        run: runExport,
        data: result
    };
    
    console.log('\n🛠️ Manual functions available:');
    console.log('- linkedinExport.extract() - Extract posts again');
    console.log('- linkedinExport.download(data) - Download data as JSON');
    console.log('- linkedinExport.copy(data) - Copy data to clipboard');
    console.log('- linkedinExport.summary(data) - Show summary');
    console.log('- linkedinExport.run() - Run full export again');
    console.log('- linkedinExport.data - Access extracted data');
    
})();
