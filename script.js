// ── DOM REFERENCES ──
const sidebar            = document.getElementById('sidebar');
const logoBtn            = document.getElementById('logoBtn');
const collapseBtn        = document.getElementById('collapseBtn');
const newSessionBtn      = document.getElementById('newSessionBtn');
const logoutBtn          = document.getElementById('logoutBtn');
const visualTitle        = document.getElementById('visualTitle');
const chatContainer      = document.getElementById('chatContainer');
const chatInput          = document.getElementById('chatInput');
const loadingOverlay     = document.getElementById('loadingOverlay');
const sendBtn            = document.getElementById('sendBtn');
const exportBtn          = document.getElementById('exportBtn');
const exportLabel        = document.getElementById('exportLabel');
const exportDropdown     = document.getElementById('exportDropdown');
const exportCurrent      = document.getElementById('exportCurrent');
const exportCurrentLabel = document.getElementById('exportCurrentLabel');
const exportAll          = document.getElementById('exportAll');
const canvasWrap         = document.getElementById('canvasWrap');
const blankState         = document.getElementById('blankState');
const sessionList        = document.getElementById('sessionList');
const video              = document.getElementById('visualVideo');
const videoWrap          = document.getElementById('videoWrap');
const vcPlayPause        = document.getElementById('vcPlayPause');
const vcPlayIcon         = document.getElementById('vcPlayIcon');
const vcTime             = document.getElementById('vcTime');
const vcScrub            = document.getElementById('vcScrub');
const vcScrubFill        = document.getElementById('vcScrubFill');
const vcFullscreen       = document.getElementById('vcFullscreen');
const vcFsIcon           = document.getElementById('vcFsIcon');
const seriesNav          = document.getElementById('seriesNav');
const titleView          = document.getElementById('titleView');
const navPrev            = document.getElementById('navPrev');
const navNext            = document.getElementById('navNext');
const navLabel           = document.getElementById('navLabel');
const toast              = document.getElementById('toast');
const logoutModal        = document.getElementById('logoutModal');
const logoutBackdrop     = document.getElementById('logoutBackdrop');
const logoutCancel       = document.getElementById('logoutCancel');
const logoutConfirm      = document.getElementById('logoutConfirm');

// ── APP STATE ──
let sidebarOpen      = true;
let isNewSession     = true;
let currentVideoSrc  = null;
let activeSeriesId   = null;
let activeSeriesPart = null;
let activeTitle      = '';
const unlockedParts  = {};

// ─────────────────────────────────────────────────────────────────────
// VIDEO MAP
// ─────────────────────────────────────────────────────────────────────
const VIDEO_MAP = [
// ── PYTHAGOREAN THEOREM — Part 1 ─────────────────────────────────
    {
        id: 'pythagorean1',
        required: [],
        any: [
            'can you visualize the pythagorean theorem',
            'visualize the pythagorean theorem',
            'pythagorean theorem', 'pythagorean', 'pythagoras',
            'hypotenuse', 'a squared', 'a² + b²', 'a^2 + b^2',
            'right triangle theorem', 'show me the theorem',
            'what the pythagorean'
        ],
        excluded: ['small squares', 'equal the big', 'squares equal', 'squares actually'],
        src: 'media/videos/pythagorean/1080p60/PT1.mp4',
        title: 'Pythagorean Theorem — Part 1',
        seriesId: 'pythagorean',
        seriesPart: 1,
        seriesLabel: 'The theorem'
    },

    // ── PYTHAGOREAN THEOREM — Part 2 ─────────────────────────────────
    {
        id: 'pythagorean2',
        required: [],
        any: [
            'small squares', 'equal the big', 'squares equal',
            'squares actually equal', 'show me how the small',
            'how the small squares', 'small squares actually'
        ],
        excluded: [],
        src: 'media/videos/pythagorean/1080p60/PT2.mp4',
        title: 'Pythagorean Theorem — Part 2',
        seriesId: 'pythagorean',
        seriesPart: 2,
        seriesLabel: 'Area proof'
    },

    // ── LINEAR EQUATIONS — Part 1 ────────────────────────────────────
    {
        id: 'equations1',
        required: [],
        any: [
            'y = 2x', 'y=2x', 'y = -x', 'y=-x',
            'two linear equations', 'two lines',
            'plot the lines', 'graph the lines', 'graph two',
            'show how two linear', 'how do two lines',
            'relate to each other', 'how do they relate',
            'linear equations on a graph', 'graph linear'
        ],
        excluded: ['intersect', 'intersection', 'substitution', 'solve', 'solution'],
        src: 'media/videos/equation/1080p60/equations1.mp4',
        title: 'Systems of Linear Equations — Part 1',
        seriesId: 'equations',
        seriesPart: 1,
        seriesLabel: 'Plotting the lines'
    },

    // ── LINEAR EQUATIONS — Part 2 ────────────────────────────────────
    {
        id: 'equations2',
        required: [],
        any: [
            'intersect', 'intersection', 'where do the lines meet',
            'where they meet', 'find where the lines',
            'substitution method', 'solve the system',
            'solve for x and y', 'find x and y',
            'solve two linear', 'solution of the system',
            'systems of equations solve', 'find the intersection'
        ],
        excluded: ['cylinder', 'volume', 'circle', 'radius', 'height'],
        src: 'media/videos/equation/1080p60/equations2.mp4',
        title: 'Systems of Linear Equations — Part 2',
        seriesId: 'equations',
        seriesPart: 2,
        seriesLabel: 'Solving by substitution'
    },

    // ── CYLINDER — Part 1 ────────────────────────────────────────────
    {
        id: 'cylinder1',
        required: ['cylinder'],
        any: [
            'what is a cylinder', 'what are its parts', 'parts of a cylinder',
            'cylinder parts', 'define cylinder', 'cylinder definition',
            'cylinder look like', 'describe a cylinder',
            'what does a cylinder', 'cylinder and its parts',
            'identify the parts', 'components of a cylinder'
        ],
        excluded: ['formula', 'volume', 'calculate', 'compute', 'find the volume',
                   'derive', 'example', 'dimensions', 'radius', 'height', 'given'],
        src: 'media/videos/cylinder/1080p60/cylinder1.mp4',
        title: 'Volume of a Cylinder — Part 1',
        seriesId: 'cylinder',
        seriesPart: 1,
        seriesLabel: 'Parts of a cylinder'
    },

    // ── CYLINDER — Part 2 ────────────────────────────────────────────
    {
        id: 'cylinder2',
        required: ['cylinder'],
        any: [
            'formula for the volume', 'volume formula', 'where does the formula',
            'where does it come from', 'derive the formula', 'derive the volume',
            'derivation of the volume', 'why is the formula',
            'how is the volume formula', 'what is the formula for the volume',
            'formula come from', 'volume of a cylinder formula',
            'what is the volume formula'
        ],
        excluded: ['example', 'given its dimensions', 'given a radius',
                   'given the radius', 'calculate', 'compute', 'find the volume of a cylinder with',
                   'radius of', 'height of', 'r =', 'h ='],
        src: 'media/videos/cylinder/1080p60/cylinder2.mp4',
        title: 'Volume of a Cylinder — Part 2',
        seriesId: 'cylinder',
        seriesPart: 2,
        seriesLabel: 'Volume formula'
    },

    // ── CYLINDER — Part 3 ────────────────────────────────────────────
    {
        id: 'cylinder3',
        required: ['cylinder'],
        any: [
            'example', 'given its dimensions', 'given the dimensions',
            'find the volume of a cylinder', 'calculate the volume of a cylinder',
            'compute the volume of a cylinder', 'solve for the volume of a cylinder',
            'how do you find the volume', 'how to find the volume of a cylinder',
            'volume of a cylinder with', 'radius and height',
            'given a radius', 'given the radius', 'given the height'
        ],
        excluded: [],
        src: 'media/videos/cylinder/1080p60/cylinder3.mp4',
        title: 'Volume of a Cylinder — Part 3',
        seriesId: 'cylinder',
        seriesPart: 3,
        seriesLabel: 'Finding the volume'
    }
];

// ── MATCHING ENGINE ──
function matchVideo(query) {
    const q = query.toLowerCase();
    for (const entry of VIDEO_MAP) {
        if (entry.excluded && entry.excluded.some(kw => q.includes(kw))) continue;
        if (entry.required && entry.required.length > 0) {
            if (!entry.required.every(kw => q.includes(kw))) continue;
        }
        if (entry.any && entry.any.length > 0) {
            if (!entry.any.some(kw => q.includes(kw))) continue;
        }
        return entry;
    }
    return null;
}

// ── HELPERS ──
function getSeriesEntries(seriesId) {
    return VIDEO_MAP
        .filter(e => e.seriesId === seriesId)
        .sort((a, b) => a.seriesPart - b.seriesPart);
}

function unlockSeriesPart(seriesId, part) {
    if (!unlockedParts[seriesId] || unlockedParts[seriesId] < part) {
        unlockedParts[seriesId] = part;
    }
}

function escapeHTML(str) {
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}

function fmtTime(s) {
    const m   = Math.floor(s / 60);
    const sec = Math.floor(s % 60).toString().padStart(2, '0');
    return `${m}:${sec}`;
}

// ── VIDEO ──
function loadVideo(src, entry, fromChat = false) {
    currentVideoSrc = src;
    video.src = src;
    videoWrap.style.display = 'block';
    video.load();
    video.play().catch(err => console.warn('Autoplay prevented:', err));

    if (entry?.seriesId) {
        activeSeriesId   = entry.seriesId;
        activeSeriesPart = entry.seriesPart;
        if (fromChat) unlockSeriesPart(entry.seriesId, entry.seriesPart);
    } else {
        activeSeriesId   = null;
        activeSeriesPart = null;
    }
    updateSeriesNav();
    updateExportDropdown();
}

function hideVideo() {
    video.pause();
    video.removeAttribute('src');
    video.load();
    videoWrap.style.display = 'none';
    currentVideoSrc  = null;
    activeSeriesId   = null;
    activeSeriesPart = null;
    seriesNav.style.display = 'none';
    titleView.style.display = 'flex';
}

function updateSeriesNav() {
    if (!currentVideoSrc) {
        seriesNav.style.display = 'none';
        titleView.style.display = 'flex';
        return;
    }

    seriesNav.style.display = 'flex';
    titleView.style.display = 'none';

    if (!activeSeriesId) {
        const entry = VIDEO_MAP.find(e => e.src === currentVideoSrc);
        navLabel.textContent = entry?.title ?? '';
        navPrev.disabled     = true;
        navNext.disabled     = true;
        return;
    }

    const parts       = getSeriesEntries(activeSeriesId);
    const current     = parts.find(p => p.seriesPart === activeSeriesPart);
    const maxUnlocked = unlockedParts[activeSeriesId] ?? 1;

    navLabel.textContent = current?.seriesLabel ?? '';
    navPrev.disabled     = activeSeriesPart <= 1;

    const nextPart   = activeSeriesPart + 1;
    const nextExists = parts.some(p => p.seriesPart === nextPart);
    navNext.disabled = !(nextExists && nextPart <= maxUnlocked);
}

// ── VIDEO CONTROLS ──
let hideTimer = null;

function showControls() { videoWrap.classList.add('controls-visible'); }
function hideControls() { videoWrap.classList.remove('controls-visible'); }
function scheduleHide() {
    clearTimeout(hideTimer);
    hideTimer = setTimeout(hideControls, 2000);
}

videoWrap.addEventListener('mouseenter', () => {
    showControls();
    if (!video.paused) scheduleHide();
});
videoWrap.addEventListener('mousemove', () => {
    showControls();
    if (!video.paused) scheduleHide();
    else clearTimeout(hideTimer);
});
videoWrap.addEventListener('mouseleave', () => {
    clearTimeout(hideTimer);
    hideControls();
});

vcPlayPause.addEventListener('click', () => {
    if (video.paused) video.play();
    else video.pause();
});
video.addEventListener('play', () => {
    vcPlayIcon.className = 'ph-fill ph-pause';
    scheduleHide();
});
video.addEventListener('pause', () => {
    vcPlayIcon.className = 'ph-fill ph-play';
    clearTimeout(hideTimer);
});
video.addEventListener('ended', () => {
    vcPlayIcon.className = 'ph-fill ph-play';
    clearTimeout(hideTimer);
    hideControls();
});

video.addEventListener('timeupdate', () => {
    if (!video.duration) return;
    const pct = (video.currentTime / video.duration) * 100;
    vcScrubFill.style.width = `${pct}%`;
    vcScrub.value = Math.round((video.currentTime / video.duration) * 1000);
    vcTime.textContent = `${fmtTime(video.currentTime)} / ${fmtTime(video.duration)}`;
});
video.addEventListener('loadedmetadata', () => {
    vcTime.textContent = `0:00 / ${fmtTime(video.duration)}`;
});
vcScrub.addEventListener('input', () => {
    if (!video.duration) return;
    video.currentTime = (vcScrub.value / 1000) * video.duration;
});

vcFullscreen.addEventListener('click', () => {
    if (!document.fullscreenElement) videoWrap.requestFullscreen();
    else document.exitFullscreen();
});
document.addEventListener('fullscreenchange', () => {
    vcFsIcon.className = document.fullscreenElement ? 'ph ph-arrows-in' : 'ph ph-arrows-out';
});

// ── SERIES NAV ARROWS ──
navPrev.addEventListener('click', () => {
    const parts  = getSeriesEntries(activeSeriesId);
    const target = parts.find(p => p.seriesPart === activeSeriesPart - 1);
    if (target) loadVideo(target.src, target);
});
navNext.addEventListener('click', () => {
    const parts  = getSeriesEntries(activeSeriesId);
    const target = parts.find(p => p.seriesPart === activeSeriesPart + 1);
    if (target) loadVideo(target.src, target);
});

// ── SIDEBAR ──
function toggleSidebar() {
    sidebarOpen = !sidebarOpen;
    sidebar.classList.toggle('collapsed', !sidebarOpen);
    if (sidebarOpen) {
        sidebar.classList.add('animating');
        setTimeout(() => sidebar.classList.remove('animating'), 260);
    }
}
collapseBtn.addEventListener('click', toggleSidebar);
logoBtn.addEventListener('click', () => { if (!sidebarOpen) toggleSidebar(); });

// ── SESSION HELPERS ──
function setActiveSession(btn) {
    document.querySelectorAll('.session-btn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
}

function bindSessionBtn(btn) {
    btn.addEventListener('click', () => {
        setActiveSession(btn);
        visualTitle.textContent = btn.dataset.title;
        isNewSession = false;
        blankState.classList.add('hidden');
        chatContainer.innerHTML = `<div class="bubble-ai fade-in">Hello! Ask me anything about <strong>${escapeHTML(btn.dataset.title)}</strong> and I'll generate a visual explanation for you.</div>`;
        if (btn.dataset.videoSrc) {
            const restoredEntry = VIDEO_MAP.find(e => e.src === btn.dataset.videoSrc) ?? null;
            loadVideo(btn.dataset.videoSrc, restoredEntry);
        } else {
            hideVideo();
            blankState.classList.remove('hidden');
        }
    });
}

sessionList.querySelectorAll('.session-btn').forEach(bindSessionBtn);

// ── NEW SESSION ──
newSessionBtn.addEventListener('click', () => {
    setActiveSession(null);
    visualTitle.textContent = 'New Session';
    isNewSession = true;
    hideVideo();
    blankState.classList.remove('hidden');
    const title = blankState.querySelector('.blank-title');
    const icon  = blankState.querySelector('.blank-icon');
    title.style.animation = 'none';
    icon.style.animation  = 'none';
    requestAnimationFrame(() => requestAnimationFrame(() => {
        title.style.animation = '';
        icon.style.animation  = '';
    }));
    chatContainer.innerHTML = `<div class="bubble-ai fade-in">Hello! Ask me a math question and I'll generate a visual explanation for you.</div>`;
});

// ── CHAT ──
chatInput.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(); }
});
chatInput.addEventListener('input', function () {
    this.style.height = 'auto';
    this.style.height = `${this.scrollHeight}px`;
});

function setInputLocked(locked) {
    chatInput.disabled          = locked;
    sendBtn.disabled            = locked;
    chatInput.style.opacity     = locked ? '0.4' : '';
    sendBtn.style.opacity       = locked ? '0.4' : '';
    sendBtn.style.pointerEvents = locked ? 'none' : '';
}

function sendMessage() {
    const text = chatInput.value.trim();
    if (!text) return;

    let activeBtn = document.querySelector('.session-btn.active');
    if (isNewSession) {
        isNewSession = false;
        const label = text.length > 30 ? `${text.slice(0, 30)}…` : text;
        const btn   = document.createElement('button');
        btn.className     = 'session-btn';
        btn.dataset.title = label;
        const dot   = document.createElement('span');
        dot.className = 's-dot';
        const lbl   = document.createElement('span');
        lbl.className   = 's-label';
        lbl.textContent = label;
        btn.append(dot, lbl);
        bindSessionBtn(btn);
        sessionList.insertBefore(btn, sessionList.firstChild);
        setActiveSession(btn);
        activeBtn = btn;
    }

    blankState.classList.add('hidden');

    const userBubble = document.createElement('div');
    userBubble.className   = 'bubble-user fade-in';
    userBubble.textContent = text;
    chatContainer.appendChild(userBubble);

    chatInput.value = '';
    chatInput.style.height = 'auto';
    chatContainer.scrollTop = chatContainer.scrollHeight;

    const match = matchVideo(text);
    setInputLocked(true);
    loadingOverlay.classList.add('show');

    const delay = 3000 + Math.random() * 2000;
    setTimeout(() => {
        loadingOverlay.classList.remove('show');
        setInputLocked(false);

        if (match) {
            if (activeBtn) activeBtn.dataset.videoSrc = match.src;
            loadVideo(match.src, match, true);
            chatContainer.insertAdjacentHTML('beforeend',
                `<div class="bubble-ai bubble-status fade-in">✦ Visualization ready</div>`);
        } else {
            chatContainer.insertAdjacentHTML('beforeend',
                `<div class="bubble-ai fade-in">I can visualize topics like the <strong>Pythagorean Theorem</strong>, <strong>Systems of Linear Equations</strong>, or the <strong>Volume of a Cylinder</strong>. Try asking about one of those!</div>`);
        }

        chatContainer.scrollTop = chatContainer.scrollHeight;
    }, delay);
}

sendBtn.addEventListener('click', sendMessage);

// ── LOGOUT MODAL ──
function openLogoutModal() {
    logoutModal.classList.add('show');
    logoutConfirm.focus();
}
function closeLogoutModal() {
    logoutModal.classList.remove('show');
}

logoutBtn.addEventListener('click', openLogoutModal);
logoutCancel.addEventListener('click', closeLogoutModal);
logoutBackdrop.addEventListener('click', closeLogoutModal);
logoutConfirm.addEventListener('click', () => {
    window.location.href = 'login.html';
});
document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && logoutModal.classList.contains('show')) {
        closeLogoutModal();
    }
});

// ── EXPORT ──
let toastTimer = null;

function showToast(msg) {
    toast.querySelector('span').textContent = msg || 'Export saved successfully';
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 2500);
}

function triggerDownload(src) {
    const a = document.createElement('a');
    a.href     = src;
    a.download = src.split('/').pop();
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
}

function closeDropdown() {
    exportDropdown.classList.remove('open');
    exportBtn.classList.remove('open');
}

function updateExportDropdown() {
    if (activeSeriesId) {
        const maxUnlocked = unlockedParts[activeSeriesId] ?? 1;
        exportCurrentLabel.textContent = maxUnlocked >= 2 ? 'Download this part' : 'Download';
        exportAll.style.display = maxUnlocked >= 2 ? 'flex' : 'none';
    } else {
        exportCurrentLabel.textContent = 'Download';
        exportAll.style.display = 'none';
    }
}

exportBtn.addEventListener('click', () => {
    if (!currentVideoSrc) {
        showToast('No visualization to export yet');
        return;
    }
    updateExportDropdown();
    const isOpen = exportDropdown.classList.toggle('open');
    exportBtn.classList.toggle('open', isOpen);
});

document.addEventListener('click', e => {
    if (!exportBtn.closest('#exportWrap').contains(e.target)) {
        closeDropdown();
    }
});

exportCurrent.addEventListener('click', () => {
    closeDropdown();
    exportLabel.textContent = 'Exporting...';
    triggerDownload(currentVideoSrc);
    setTimeout(() => {
        exportLabel.textContent = 'Export';
        showToast('Export saved successfully');
    }, 1200);
});

exportAll.addEventListener('click', () => {
    closeDropdown();
    exportLabel.textContent = 'Exporting...';
    const maxUnlocked = unlockedParts[activeSeriesId] ?? 1;
    const parts = getSeriesEntries(activeSeriesId).filter(e => e.seriesPart <= maxUnlocked);
    parts.forEach((entry, i) => {
        setTimeout(() => triggerDownload(entry.src), i * 400);
    });
    setTimeout(() => {
        exportLabel.textContent = 'Export';
        showToast(`${parts.length} files downloaded`);
    }, parts.length * 400 + 800);
});