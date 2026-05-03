// API Base URL
const API_BASE = '';

// State
let currentResults = [];
let currentFilter = 'all';
let settings = {
    deepSearch: false,
    normalizePhones: true,
    extractSocials: true
};

// DOM Elements
const urlInput = document.getElementById('urlInput');
const parseBtn = document.getElementById('parseBtn');
const clearBtn = document.getElementById('clearBtn');
const liveTerminal = document.getElementById('liveTerminal');
const terminalContent = document.getElementById('terminalContent');
const statsGrid = document.getElementById('statsGrid');
const resultsSection = document.getElementById('resultsSection');
const resultsTableBody = document.getElementById('resultsTableBody');
const emptyResults = document.getElementById('emptyResults');
const totalParsed = document.getElementById('totalParsed');
const totalLeads = document.getElementById('totalLeads');
const selectAll = document.getElementById('selectAll');

// Drag & Drop
const dragDropZone = document.getElementById('dragDropZone');
const fileInput = document.getElementById('fileInput');

// Toggles
const toggleDeep = document.getElementById('toggleDeep');
const toggleNormalize = document.getElementById('toggleNormalize');
const toggleSocials = document.getElementById('toggleSocials');

// Export buttons
const exportJson = document.getElementById('exportJson');
const exportCsv = document.getElementById('exportCsv');
const exportExcel = document.getElementById('exportExcel');

// Filter buttons
const filterBtns = document.querySelectorAll('.filter-btn');

// Event Listeners
parseBtn.addEventListener('click', handleParse);
clearBtn.addEventListener('click', handleClear);
exportJson.addEventListener('click', () => handleExport('json'));
exportCsv.addEventListener('click', () => handleExport('csv'));
exportExcel.addEventListener('click', () => handleExport('excel'));
selectAll.addEventListener('change', handleSelectAll);

// Toggle switches
toggleDeep.addEventListener('click', () => toggleSetting(toggleDeep, 'deepSearch'));
toggleNormalize.addEventListener('click', () => toggleSetting(toggleNormalize, 'normalizePhones'));
toggleSocials.addEventListener('click', () => toggleSetting(toggleSocials, 'extractSocials'));

// Drag & Drop
dragDropZone.addEventListener('click', () => fileInput.click());
dragDropZone.addEventListener('dragover', handleDragOver);
dragDropZone.addEventListener('dragleave', handleDragLeave);
dragDropZone.addEventListener('drop', handleDrop);
fileInput.addEventListener('change', handleFileSelect);

// Filters
filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.filter;
        applyFilter();
    });
});

// Toggle Setting
function toggleSetting(element, setting) {
    element.classList.toggle('active');
    settings[setting] = element.classList.contains('active');
}

// Drag & Drop Handlers
function handleDragOver(e) {
    e.preventDefault();
    dragDropZone.classList.add('drag-over');
}

function handleDragLeave(e) {
    e.preventDefault();
    dragDropZone.classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    dragDropZone.classList.remove('drag-over');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        processFile(files[0]);
    }
}

function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length > 0) {
        processFile(files[0]);
    }
}

function processFile(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        const content = e.target.result;
        const urls = content.split('\n')
            .map(line => line.trim())
            .filter(line => line.length > 0 && !line.startsWith('#'));

        urlInput.value = urls.join('\n');
        showNotification(`Loaded ${urls.length} URLs from file`, 'success');
    };
    reader.readAsText(file);
}

// Terminal Functions
function addTerminalLine(status, message, url = '') {
    const time = new Date().toLocaleTimeString('ru-RU', { hour12: false });
    const line = document.createElement('div');
    line.className = 'terminal-line';
    line.innerHTML = `
        <span class="terminal-time">[${time}]</span>
        <span class="terminal-status ${status}">[${status.toUpperCase()}]</span>
        <span class="terminal-message">${url ? url + ' → ' : ''}${message}</span>
    `;
    terminalContent.appendChild(line);
    terminalContent.scrollTop = terminalContent.scrollHeight;
}

function clearTerminal() {
    terminalContent.innerHTML = '';
}

// Update Stats
function updateStats(results) {
    const parsed = results.length;
    const emails = results.reduce((sum, r) => sum + (r.emails?.length || 0), 0);
    const phones = results.reduce((sum, r) => sum + (r.phones?.length || 0), 0);
    const addresses = results.reduce((sum, r) => sum + (r.addresses?.length || 0), 0);
    const leads = emails + phones + addresses;

    totalParsed.textContent = parsed;
    totalLeads.textContent = leads;

    document.getElementById('statChecked').textContent = parsed;
    document.getElementById('statEmails').textContent = emails;
    document.getElementById('statPhones').textContent = phones;
    document.getElementById('statAddresses').textContent = addresses;
}

// Calculate Lead Score
function calculateLeadScore(result) {
    let score = 0;
    if (result.emails?.length > 0) score++;
    if (result.phones?.length > 0) score++;
    if (result.addresses?.length > 0) score++;
    if (result.socials?.length > 0) score += 0.5;
    return Math.min(Math.ceil(score), 3);
}

// Create Lead Score Stars
function createLeadScore(score) {
    const stars = [];
    for (let i = 0; i < 3; i++) {
        stars.push(`<span class="star ${i < score ? 'filled' : ''}">★</span>`);
    }
    return `<div class="lead-score">${stars.join('')}</div>`;
}

// Create Copyable Element
function createCopyable(text, type = 'text') {
    if (!text) return '<span style="color: var(--text-muted);">—</span>';

    const id = 'copy_' + Math.random().toString(36).substr(2, 9);
    let displayText = text;
    let href = '#';

    if (type === 'email') {
        href = `mailto:${text}`;
    } else if (type === 'phone') {
        href = `tel:+${text}`;
        displayText = `+${text}`;
    }

    return `
        <div class="copyable" data-copy="${text}" id="${id}">
            <span class="mono">${displayText}</span>
            <svg class="copy-icon" viewBox="0 0 16 16" fill="none">
                <path d="M5 2H11C11.5523 2 12 2.44772 12 3V11C12 11.5523 11.5523 12 11 12H5C4.44772 12 4 11.5523 4 11V3C4 2.44772 4.44772 2 5 2Z" stroke="currentColor" stroke-width="1.5"/>
                <path d="M8 12V14H13V6H12" stroke="currentColor" stroke-width="1.5"/>
            </svg>
        </div>
    `;
}

// Create Social Icons
function createSocialIcons(socials) {
    if (!socials || socials.length === 0) {
        return '<span style="color: var(--text-muted);">—</span>';
    }

    const icons = socials.map(url => {
        let platform = 'link';
        let icon = '🔗';

        if (url.includes('vk.com')) {
            platform = 'vk';
            icon = 'VK';
        } else if (url.includes('t.me') || url.includes('telegram')) {
            platform = 'telegram';
            icon = 'TG';
        } else if (url.includes('instagram')) {
            platform = 'instagram';
            icon = 'IG';
        } else if (url.includes('facebook')) {
            platform = 'facebook';
            icon = 'FB';
        }

        return `<a href="${url}" target="_blank" class="social-icon ${platform}" title="${url}">${icon}</a>`;
    }).join('');

    return `<div class="social-icons">${icons}</div>`;
}

// Display Results in Table
function displayResults(results) {
    resultsTableBody.innerHTML = '';

    if (results.length === 0) {
        emptyResults.style.display = 'block';
        resultsSection.style.display = 'block';
        return;
    }

    emptyResults.style.display = 'none';

    results.forEach((result, index) => {
        const row = document.createElement('tr');
        row.dataset.index = index;

        const score = calculateLeadScore(result);
        const hasEmail = result.emails?.length > 0;
        const hasPhone = result.phones?.length > 0;

        row.dataset.hasEmail = hasEmail;
        row.dataset.hasPhone = hasPhone;
        row.dataset.score = score;
        row.dataset.status = result.status;

        const emailsHtml = result.emails?.map(e => createCopyable(e, 'email')).join('') || '<span style="color: var(--text-muted);">—</span>';
        const phonesHtml = result.phones?.map(p => createCopyable(p, 'phone')).join('') || '<span style="color: var(--text-muted);">—</span>';
        const addressesHtml = result.addresses?.map(a => `<div style="margin-bottom: 0.5rem;">${a}</div>`).join('') || '<span style="color: var(--text-muted);">—</span>';

        row.innerHTML = `
            <td><input type="checkbox" class="table-checkbox row-checkbox"></td>
            <td><a href="${result.url}" target="_blank" class="table-url">${result.url}</a></td>
            <td>${emailsHtml}</td>
            <td>${phonesHtml}</td>
            <td>${addressesHtml}</td>
            <td>${createSocialIcons(result.socials)}</td>
            <td>${createLeadScore(score)}</td>
            <td>
                <span class="status-badge ${result.status}">
                    <span class="status-dot"></span>
                    ${result.status === 'success' ? 'Success' : 'Error'}
                </span>
            </td>
        `;

        resultsTableBody.appendChild(row);
    });

    // Add copy functionality
    document.querySelectorAll('.copyable').forEach(el => {
        el.addEventListener('click', function() {
            const text = this.dataset.copy;
            navigator.clipboard.writeText(text).then(() => {
                this.classList.add('copied');
                setTimeout(() => this.classList.remove('copied'), 1000);
            });
        });
    });

    resultsSection.style.display = 'block';
}

// Apply Filter
function applyFilter() {
    const rows = resultsTableBody.querySelectorAll('tr');

    rows.forEach(row => {
        let show = true;

        switch(currentFilter) {
            case 'with-email':
                show = row.dataset.hasEmail === 'true';
                break;
            case 'with-phone':
                show = row.dataset.hasPhone === 'true';
                break;
            case 'hot-leads':
                show = row.dataset.score === '3';
                break;
            case 'hide-empty':
                show = row.dataset.hasEmail === 'true' || row.dataset.hasPhone === 'true';
                break;
        }

        row.style.display = show ? '' : 'none';
    });
}

// Handle Parse
async function handleParse() {
    const urls = urlInput.value
        .split('\n')
        .map(url => url.trim())
        .filter(url => url.length > 0);

    if (urls.length === 0) {
        showNotification('Please enter at least one URL', 'error');
        return;
    }

    const invalidUrls = urls.filter(url => !isValidUrl(url));
    if (invalidUrls.length > 0) {
        showNotification(`Invalid URLs: ${invalidUrls.slice(0, 3).join(', ')}${invalidUrls.length > 3 ? '...' : ''}`, 'error');
        return;
    }

    // Show terminal and stats
    liveTerminal.style.display = 'block';
    statsGrid.style.display = 'grid';
    clearTerminal();

    parseBtn.disabled = true;
    clearBtn.disabled = true;

    addTerminalLine('success', `Starting lead collection for ${urls.length} URLs...`);

    try {
        // Simulate real-time updates
        urls.forEach((url, index) => {
            setTimeout(() => {
                addTerminalLine('warning', 'Analyzing homepage...', url);
            }, index * 100);
        });

        const response = await fetch(`${API_BASE}/api/parse`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ urls }),
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Parsing error');
        }

        const data = await response.json();
        currentResults = data.results;

        // Add success messages
        currentResults.forEach((result, index) => {
            setTimeout(() => {
                if (result.status === 'success') {
                    const found = [];
                    if (result.emails?.length) found.push(`${result.emails.length} email(s)`);
                    if (result.phones?.length) found.push(`${result.phones.length} phone(s)`);
                    if (result.addresses?.length) found.push(`${result.addresses.length} address(es)`);

                    addTerminalLine('success', `Found: ${found.join(', ') || 'No data'}`, result.url);
                } else {
                    addTerminalLine('error', result.error || 'Unknown error', result.url);
                }
            }, urls.length * 100 + index * 50);
        });

        setTimeout(() => {
            addTerminalLine('success', `✓ Collection complete! Found ${totalLeads.textContent} leads from ${urls.length} websites`);
            displayResults(currentResults);
            updateStats(currentResults);
            showNotification('Lead collection completed successfully!', 'success');
        }, urls.length * 100 + currentResults.length * 50 + 500);

    } catch (error) {
        console.error('Parse error:', error);
        addTerminalLine('error', error.message);
        showNotification(error.message, 'error');
    } finally {
        parseBtn.disabled = false;
        clearBtn.disabled = false;
    }
}

// Handle Clear
function handleClear() {
    urlInput.value = '';
    liveTerminal.style.display = 'none';
    statsGrid.style.display = 'none';
    resultsSection.style.display = 'none';
    currentResults = [];
    updateStats([]);
}

// Handle Select All
function handleSelectAll() {
    const checkboxes = document.querySelectorAll('.row-checkbox');
    checkboxes.forEach(cb => cb.checked = selectAll.checked);
}

// Handle Export
async function handleExport(format) {
    if (currentResults.length === 0) {
        showNotification('No data to export', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/api/export/${format}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ results: currentResults }),
        });

        if (!response.ok) {
            throw new Error('Export error');
        }

        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `leads_${Date.now()}.${format === 'excel' ? 'xlsx' : format}`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);

        showNotification(`${format.toUpperCase()} file downloaded successfully!`, 'success');
    } catch (error) {
        console.error('Export error:', error);
        showNotification(error.message, 'error');
    }
}

// Validate URL
function isValidUrl(string) {
    try {
        const url = new URL(string);
        return url.protocol === 'http:' || url.protocol === 'https:';
    } catch (_) {
        return false;
    }
}

// Show Notification
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem 1.5rem;
        background: ${type === 'success' ? '#10B981' : type === 'error' ? '#EF4444' : '#3B82F6'};
        color: white;
        border-radius: 10px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
        z-index: 1000;
        font-weight: 500;
        animation: slideIn 0.3s ease;
        max-width: 400px;
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Add animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
