---
title: Tech Radar chart
hide: [toc]
---

# Tech Radar chart

Each number is a technology, tool or method. The closer it is to the middle, the surer I am about it. Choose a number to see what I think of it.

The [Tech Radar](../radar/) page says what the rings mean and how to make a radar of your own. The [directory](../radar/directory/) lists every entry from A to Z.

<div id="radar-container" class="radar-app-root">

  <!-- Mobile View Switcher (Visible on mobile/tablet) -->
  <div class="radar-mobile-switcher">
    <button type="button" id="tab-canvas-btn" class="mobile-tab-btn active-tab">Chart</button>
    <button type="button" id="tab-list-btn" class="mobile-tab-btn">List</button>
  </div>

  <!-- Controls Toolbar -->
  <div class="radar-toolbar">
    <!-- Search box -->
    <div class="radar-search-box">
      <input type="text" id="radar-search" placeholder="Search" 
             aria-label="Search the radar" />
    </div>

    <!-- Quadrant Filter -->
    <div class="radar-quad-filter">
      <label for="radar-quad-select" class="radar-label">Part:</label>
      <select id="radar-quad-select" aria-label="Choose a part of the radar">
        <option value="all">All</option>
        <option value="languages-and-frameworks">Languages and frameworks</option>
        <option value="platforms-and-operations">Platforms and operations</option>
        <option value="tools-and-utilities">Tools and utilities</option>
        <option value="methods-and-patterns">Methods and patterns</option>
      </select>
    </div>

    <!-- Ring Filter Buttons -->
    <div class="radar-ring-filter">
      <span class="radar-label">Ring:</span>
      <div class="ring-btn-group">
        <button type="button" class="ring-filter-btn" data-ring="all">All</button>
        <button type="button" class="ring-filter-btn" data-ring="adopt">Adopt</button>
        <button type="button" class="ring-filter-btn" data-ring="trial">Trial</button>
        <button type="button" class="ring-filter-btn" data-ring="assess">Assess</button>
        <button type="button" class="ring-filter-btn" data-ring="hold">Hold</button>
      </div>
    </div>

    <!-- Domain Tag Filter -->
    <div class="radar-tag-filter">
      <span class="radar-label">Topic:</span>
      <div class="tag-btn-group" id="radar-tag-group">
        <button type="button" class="tag-filter-chip active-tag-chip" data-tag="all">All</button>
        <button type="button" class="tag-filter-chip" data-tag="architecture">architecture</button>
        <button type="button" class="tag-filter-chip" data-tag="cloud">cloud</button>
        <button type="button" class="tag-filter-chip" data-tag="data">data</button>
        <button type="button" class="tag-filter-chip" data-tag="delivery">delivery</button>
        <button type="button" class="tag-filter-chip" data-tag="docs">docs</button>
        <button type="button" class="tag-filter-chip" data-tag="embedded">embedded</button>
        <button type="button" class="tag-filter-chip" data-tag="iot">IoT</button>
        <button type="button" class="tag-filter-chip" data-tag="security">security</button>
      </div>
    </div>
  </div>

  <!-- Radar Graphic Canvas Card -->
  <div id="radar-canvas-panel" class="radar-canvas-card">
    <div id="radar-svg-wrapper" class="radar-svg-container">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="100%" height="auto" style="width: 100%; max-width: 800px; height: auto; aspect-ratio: 1 / 1; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; display: block; margin: 0 auto;">
        <defs>
          <radialGradient id="grad-adopt" cx="50%" cy="50%" r="50%"><stop offset="0%" style="stop-color: var(--nt-p-mint)" stop-opacity="0.18"/><stop offset="100%" style="stop-color: var(--nt-p-mint)" stop-opacity="0.08"/></radialGradient>
          <radialGradient id="grad-trial" cx="50%" cy="50%" r="50%"><stop offset="0%" style="stop-color: var(--nt-p-sky)" stop-opacity="0.15"/><stop offset="100%" style="stop-color: var(--nt-p-sky)" stop-opacity="0.06"/></radialGradient>
          <radialGradient id="grad-assess" cx="50%" cy="50%" r="50%"><stop offset="0%" style="stop-color: var(--nt-p-peach)" stop-opacity="0.15"/><stop offset="100%" style="stop-color: var(--nt-p-peach)" stop-opacity="0.06"/></radialGradient>
          <radialGradient id="grad-hold" cx="50%" cy="50%" r="50%"><stop offset="0%" style="stop-color: var(--nt-p-rose)" stop-opacity="0.12"/><stop offset="100%" style="stop-color: var(--nt-p-rose)" stop-opacity="0.05"/></radialGradient>
          <filter id="blip-shadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.5" flood-color="#000" flood-opacity="0.25"/></filter>
        </defs>
        <rect class="radar-svg-bg" width="800" height="800" rx="16" />
<!-- radar.py: drawing -->
        <circle cx="400" cy="400" r="350" fill="url(#grad-hold)" style="stroke: var(--nt-p-rose)" stroke-width="1.5" stroke-dasharray="4,4"/>
        <circle cx="400" cy="400" r="312" fill="url(#grad-assess)" style="stroke: var(--nt-p-peach)" stroke-width="1.5" stroke-dasharray="4,4"/>
        <circle cx="400" cy="400" r="250" fill="url(#grad-trial)" style="stroke: var(--nt-p-sky)" stroke-width="1.5" stroke-dasharray="4,4"/>
        <circle cx="400" cy="400" r="215" fill="url(#grad-adopt)" style="stroke: var(--nt-p-mint)" stroke-width="2"/>
        <line class="radar-grid-line" x1="45" y1="400" x2="755" y2="400" stroke-width="2" />
        <line class="radar-grid-line" x1="400" y1="45" x2="400" y2="755" stroke-width="2" />
        <text class="radar-ring-label ring-adopt" x="400" y="281.5" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5">ADOPT</text>
        <text class="radar-ring-label ring-trial" x="400" y="171.5" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5">TRIAL</text>
        <text class="radar-ring-label ring-assess" x="400" y="123" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5">ASSESS</text>
        <text class="radar-ring-label ring-hold" x="400" y="73" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5">HOLD</text>
        <text class="radar-quad-title" x="55" y="38" font-size="15" font-weight="800">Languages and frameworks</text>
        <text class="radar-quad-title" x="745" text-anchor="end" y="38" font-size="15" font-weight="800">Platforms and operations</text>
        <text class="radar-quad-title" x="55" y="775" font-size="15" font-weight="800">Tools and utilities</text>
        <text class="radar-quad-title" x="745" text-anchor="end" y="775" font-size="15" font-weight="800">Methods and patterns</text>
        <g class="radar-blip" id="blip-1" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="437.6" cy="420.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="437.6" cy="420.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="437.6" y="424.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">1</text>
          <title>Agile (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-2" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="462.5" cy="430.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="462.5" cy="430.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="462.5" y="433.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">2</text>
          <title>arc42 (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-3" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="446.6" cy="451.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="446.6" cy="451.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="446.6" y="455.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">3</text>
          <title>Architecture decision records (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-4" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="490.0" cy="433.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="490.0" cy="433.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="490.0" y="436.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">4</text>
          <title>AsyncAPI (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-5" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="474.2" cy="460.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="474.2" cy="460.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="474.2" y="464.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">5</text>
          <title>Barr Group Embedded C Coding Standard (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-6" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="358.5" cy="373.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="358.5" cy="373.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="358.5" y="377.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">6</text>
          <title>C (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-7" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="311.2" cy="358.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="311.2" cy="358.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="311.2" y="362.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">7</text>
          <title>C# (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-8" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="342.4" cy="320.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="342.4" cy="320.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="342.4" y="324.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">8</text>
          <title>C++ (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-9" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="450.2" cy="481.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="450.2" cy="481.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="450.2" y="485.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">9</text>
          <title>C4 model (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-10" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="131.0" cy="318.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="131.0" cy="318.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="131.0" y="322.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">10</text>
          <title>CERT C (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-11" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="518.4" cy="431.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="518.4" cy="431.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="518.4" y="435.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">11</text>
          <title>CI/CD (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-12" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="605.0" cy="207.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="605.0" cy="207.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="605.0" y="211.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">12</text>
          <title>CloudEvents (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-13" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="131.0" cy="481.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="131.0" cy="481.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="131.0" y="484.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">13</text>
          <title>Coverity (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-14" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="659.3" cy="437.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="659.3" cy="437.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="659.3" y="441.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">14</text>
          <title>CQRS (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-15" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="508.4" cy="457.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="508.4" cy="457.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="508.4" y="460.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">15</text>
          <title>Definition of done (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-16" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="636.2" cy="513.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="636.2" cy="513.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="636.2" y="516.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">16</text>
          <title>Definition of ready (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-17" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="492.9" cy="479.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="492.9" cy="479.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="492.9" y="483.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">17</text>
          <title>Diátaxis (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-18" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="444.9" cy="369.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="444.9" cy="369.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="444.9" y="373.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">18</text>
          <title>Docker (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-19" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="472.7" cy="498.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="472.7" cy="498.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="472.7" y="502.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">19</text>
          <title>Docs as code (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-20" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="448.9" cy="512.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="448.9" cy="512.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="448.9" y="515.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">20</text>
          <title>Domain-driven design (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-21" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="545.4" cy="432.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="545.4" cy="432.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="545.4" y="436.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">21</text>
          <title>DRY (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-22" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="535.9" cy="461.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="535.9" cy="461.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="535.9" y="464.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">22</text>
          <title>Edge computing for IoT (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-23" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="521.0" cy="487.0" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="521.0" cy="487.0" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="521.0" y="490.5" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">23</text>
          <title>ETSI EN 303 645 (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-24" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="591.5" cy="578.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="591.5" cy="578.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="591.5" y="582.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">24</text>
          <title>Event sourcing (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-25" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="501.2" cy="509.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="501.2" cy="509.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="501.2" y="512.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">25</text>
          <title>Event storming (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-26" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="477.3" cy="527.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="477.3" cy="527.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="477.3" y="530.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">26</text>
          <title>Event streaming (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-27" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="450.3" cy="540.2" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="450.3" cy="540.2" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="450.3" y="543.7" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">27</text>
          <title>Event-driven architecture (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-28" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="511.4" cy="349.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="511.4" cy="349.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="511.4" y="352.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">28</text>
          <title>FreeRTOS (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-29" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="355.1" cy="430.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="355.1" cy="430.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="355.1" y="433.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">29</text>
          <title>GCC and Clang (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-30" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="260.6" cy="353.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="260.6" cy="353.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="260.6" y="356.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">30</text>
          <title>Go (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-31" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="467.1" cy="297.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="467.1" cy="297.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="467.1" y="301.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">31</text>
          <title>Google Cloud Platform (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-32" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="289.8" cy="302.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="289.8" cy="302.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="289.8" y="306.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">32</text>
          <title>GraphQL (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-33" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="572.6" cy="431.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="572.6" cy="431.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="572.6" y="435.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">33</text>
          <title>gRPC (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-34" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="565.5" cy="458.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="565.5" cy="458.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="565.5" y="461.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">34</text>
          <title>Hexagonal architecture (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-35" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="562.4" cy="605.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="562.4" cy="605.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="562.4" y="609.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">35</text>
          <title>ISO/IEC 30141 (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-36" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="336.4" cy="267.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="336.4" cy="267.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="336.4" y="271.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">36</text>
          <title>JSON (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-37" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="554.3" cy="483.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="554.3" cy="483.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="554.3" y="487.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">37</text>
          <title>Kanban (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-38" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="539.2" cy="506.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="539.2" cy="506.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="539.2" y="510.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">38</text>
          <title>KISS (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-39" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="520.7" cy="527.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="520.7" cy="527.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="520.7" y="530.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">39</text>
          <title>Layered architecture (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-40" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="499.2" cy="544.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="499.2" cy="544.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="499.2" y="548.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">40</text>
          <title>Lightweight architecture evaluation (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-41" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="208.8" cy="357.0" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="208.8" cy="357.0" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="208.8" y="360.5" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">41</text>
          <title>Markdown (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-42" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="288.6" cy="450.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="288.6" cy="450.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="288.6" y="454.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">42</text>
          <title>Mermaid (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-43" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="475.2" cy="558.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="475.2" cy="558.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="475.2" y="562.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">43</text>
          <title>Microservices (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-44" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="449.4" cy="568.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="449.4" cy="568.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="449.4" y="571.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">44</text>
          <title>MISRA C (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-45" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="301.5" cy="136.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="301.5" cy="136.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="301.5" y="140.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">45</text>
          <title>MISRA C++ (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-46" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="599.4" cy="432.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="599.4" cy="432.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="599.4" y="436.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">46</text>
          <title>Modular monolith (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-47" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="582.0" cy="341.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="582.0" cy="341.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="582.0" y="345.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">47</text>
          <title>MQTT (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-48" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="592.6" cy="460.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="592.6" cy="460.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="592.6" y="464.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">48</text>
          <title>OAuth 2.0 (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-49" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="332.9" cy="502.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="332.9" cy="502.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="332.9" y="506.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">49</text>
          <title>OpenAPI (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-50" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="581.8" cy="488.0" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="581.8" cy="488.0" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="581.8" y="491.5" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">50</text>
          <title>OWASP (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-51" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="567.2" cy="513.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="567.2" cy="513.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="567.2" y="516.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">51</text>
          <title>PEP 8 (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-52" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="218.0" cy="458.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="218.0" cy="458.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="218.0" y="461.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">52</text>
          <title>PlantUML (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-53" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="226.2" cy="309.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="226.2" cy="309.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="226.2" y="313.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">53</text>
          <title>Protocol Buffers (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-54" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="255.1" cy="268.0" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="255.1" cy="268.0" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="255.1" y="271.5" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">54</text>
          <title>Python (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-55" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="549.1" cy="536.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="549.1" cy="536.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="549.1" y="539.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">55</text>
          <title>REST (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-56" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="493.6" cy="644.7" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="493.6" cy="644.7" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="493.6" y="648.2" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">56</text>
          <title>RFC 9457 (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-57" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="697.5" cy="438.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="697.5" cy="438.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="697.5" y="442.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">57</text>
          <title>rRPC (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-58" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="293.7" cy="235.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="293.7" cy="235.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="293.7" y="238.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">58</text>
          <title>Rust (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-59" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="527.9" cy="556.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="527.9" cy="556.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="527.9" y="559.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">59</text>
          <title>Scrum (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-60" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="675.4" cy="518.9" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="675.4" cy="518.9" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="675.4" y="522.4" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">60</text>
          <title>SEI ATAM (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-61" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="632.2" cy="590.0" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="632.2" cy="590.0" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="632.2" y="593.5" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">61</text>
          <title>SEI CBAM (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-62" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="541.3" cy="271.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="541.3" cy="271.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="541.3" y="275.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">62</text>
          <title>Serverless (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-63" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="603.6" cy="620.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="603.6" cy="620.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="603.6" y="623.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">63</text>
          <title>Service-oriented architecture (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-64" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="258.7" cy="528.5" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="258.7" cy="528.5" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="258.7" y="532.0" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">64</text>
          <title>SQLite (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-65" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="301.5" cy="663.2" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="301.5" cy="663.2" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="301.5" y="666.7" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">65</text>
          <title>Structurizr (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-66" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="504.0" cy="573.2" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="504.0" cy="573.2" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="504.0" y="576.7" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">66</text>
          <title>TOGAF (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-67" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="478.0" cy="586.3" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="478.0" cy="586.3" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="478.0" y="589.8" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">67</text>
          <title>UML (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-68" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="535.3" cy="667.8" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="535.3" cy="667.8" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="535.3" y="671.3" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">68</text>
          <title>V-model (Assess)</title>
        </g>
        <g class="radar-blip" id="blip-69" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="324.9" cy="575.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="324.9" cy="575.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="324.9" y="579.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">69</text>
          <title>Visual Studio Code (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-70" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="596.8" cy="666.1" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="596.8" cy="666.1" r="10" stroke-width="1.5" style="fill: var(--nt-p-rose-ink); stroke: var(--nt-surface)" />
          <text x="596.8" y="669.6" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">70</text>
          <title>Waterfall (Hold)</title>
        </g>
        <g class="radar-blip" id="blip-71" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="450.3" cy="595.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="450.3" cy="595.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="450.3" y="599.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">71</text>
          <title>YAGNI (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-72" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="339.4" cy="213.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="339.4" cy="213.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="339.4" y="217.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">72</text>
          <title>YAML (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-73" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="475.1" cy="224.4" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="475.1" cy="224.4" r="10" stroke-width="1.5" style="fill: var(--nt-p-mint-ink); stroke: var(--nt-surface)" />
          <text x="475.1" y="227.9" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">73</text>
          <title>Yocto Project (Adopt)</title>
        </g>
        <g class="radar-blip" id="blip-74" filter="url(#blip-shadow)" style="touch-action: manipulation; cursor: pointer;">
          <circle cx="456.6" cy="694.6" r="13" fill="transparent" pointer-events="all" class="touch-target" />
          <circle cx="456.6" cy="694.6" r="10" stroke-width="1.5" style="fill: var(--nt-p-peach-ink); stroke: var(--nt-surface)" />
          <text x="456.6" y="698.1" text-anchor="middle" font-size="9" font-weight="700" style="fill: var(--nt-surface)">74</text>
          <title>Zachman Framework (Assess)</title>
        </g>
<!-- radar.py: drawing end -->
      </svg>
    </div>
    
  </div>

  <!-- Modal Popup Component -->
  <div id="radar-modal-overlay" class="radar-modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-title">
    <div id="radar-modal-card" class="radar-modal-container">
      
      <!-- Modal Header -->
      <div class="radar-modal-header">
        <div class="radar-modal-header-text">
          <div style="display: flex; align-items: center; gap: 10px;">
            <span id="modal-id" class="modal-id-badge"></span>
            <h2 id="modal-title" class="modal-title-text"></h2>
          </div>
          <div class="modal-meta-row">
            <span id="modal-ring-badge" class="modal-ring-chip"></span>
            <span id="modal-quadrant" class="modal-quadrant-text"></span>
          </div>
        </div>
        <button type="button" id="modal-close-btn" class="modal-close-button" aria-label="Close dialog">&times;</button>
      </div>

      <!-- Modal Body -->
      <div class="radar-modal-body">
        <!-- Tags Container -->
        <div id="modal-tags" class="modal-tags-container"></div>
        
        <!-- Description & Rationale -->
        <div id="modal-body-text" class="modal-body-content"></div>
      </div>

      <!-- Modal Footer -->
      <div id="modal-footer" class="radar-modal-footer">
        <div id="modal-link-container"></div>
        <button type="button" id="modal-dismiss-btn" class="modal-dismiss-btn">Dismiss</button>
      </div>
    </div>
  </div>

  <!-- Synchronized Quadrant Lists Below Radar -->
  <div id="radar-list-panel" class="radar-list-container">
    <h2 class="radar-list-title">The whole list</h2>
    <div class="radar-cards-grid" id="radar-cards-grid"></div>
  </div>

</div>

<!-- Client-side Interactive Script -->
<script>
(function() {
/* radar.py: data */
  const blipsData = [{"id": 1, "title": "Agile", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Working in short steps and learning from each one. If nothing changes after you've learned something, it's only meetings.", "x": 437.6, "y": 420.8, "link": "../primers/methods-and-delivery/agile-development/"}, {"id": 2, "title": "arc42", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "docs"], "body": "A ready-made outline for describing an architecture. Leave out the sections that you don't need.", "x": 462.5, "y": 430.4, "link": "../handbook/01-introduction-to-architecture/"}, {"id": 3, "title": "Architecture decision records", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "docs"], "body": "Writing down what you decided and why, on a page or less. It saves the next person from having the same argument.", "x": 446.6, "y": 451.5, "link": "../guides/architecture-and-design/decision-records/"}, {"id": 4, "title": "AsyncAPI", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "data"], "body": "Describing the messages that a system sends and receives, as OpenAPI does for web requests.", "x": 490.0, "y": 433.4, "link": "../primers/apis-and-data/openapi-and-asyncapi/"}, {"id": 5, "title": "Barr Group Embedded C Coding Standard", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["embedded"], "body": "Rules for embedded C that aim to prevent bugs, not just to tidy the layout. A shorter read than MISRA C.", "x": 474.2, "y": 460.9}, {"id": 6, "title": "C", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["embedded"], "body": "Small devices, drivers and anything close to the hardware. It does exactly what you say, including your mistakes, so use a coding standard and a checker.", "x": 358.5, "y": 373.9, "link": "../standards/coding/c-coding-standard/"}, {"id": 7, "title": "C#", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["cloud"], "body": "Business systems, desktop tools and test benches. A calm, productive language with good tools around it.", "x": 311.2, "y": 358.5}, {"id": 8, "title": "C++", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["embedded"], "body": "Larger embedded systems and gateways, where C gets repetitive. Agree on which parts of the language you'll use, because there's a lot of it.", "x": 342.4, "y": 320.7}, {"id": 9, "title": "C4 model", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "docs"], "body": "Drawing a system at four levels of zoom, so that each reader gets the picture they need. The first two are enough for most.", "x": 450.2, "y": 481.8, "link": "../guides/architecture-and-design/c4-model/"}, {"id": 10, "title": "CERT C", "ring": "assess", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["security", "embedded"], "body": "Rules for writing C that is harder to attack. It adds a security view to the safety view of MISRA C.", "x": 131.0, "y": 318.6, "link": "../guides/misra-c/"}, {"id": 11, "title": "CI/CD", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Building, testing and releasing every change in the same way. Small, frequent releases are easier to fix.", "x": 518.4, "y": 431.5, "link": "../primers/cloud/cicd-pipelines/"}, {"id": 12, "title": "CloudEvents", "ring": "assess", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["cloud", "data"], "body": "One agreed way to label an event: where it came from, what kind it is and when it happened. Useful when events cross between systems.", "x": 605.0, "y": 207.8}, {"id": 13, "title": "Coverity", "ring": "assess", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["security", "embedded"], "body": "Finding deep faults in code without running it. It's a paid product, so see what the free tools find first.", "x": 131.0, "y": 481.4, "link": "../primers/programming-and-tools/static-code-analysis/"}, {"id": 14, "title": "CQRS", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "data"], "body": "Separate models for reading data and for changing it. Useful when the two are very different, and extra work when they aren't.", "x": 659.3, "y": 437.7, "link": "../handbook/03-architecture-patterns/"}, {"id": 15, "title": "Definition of done", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Agreeing what \"finished\" means before you start.", "x": 508.4, "y": 457.1, "link": "../templates/checklists/definition-of-done/"}, {"id": 16, "title": "Definition of ready", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Agreeing what you need to know before you start something. Keep it short, or it becomes a reason not to start.", "x": 636.2, "y": 513.4, "link": "../templates/checklists/definition-of-ready/"}, {"id": 17, "title": "Diátaxis", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["docs"], "body": "Sorting documents into four kinds: lessons, how-to guides, reference and explanation. Most confusing pages are two kinds at once.", "x": 492.9, "y": 479.8, "link": "../guides/docs-diagrams-and-architecture-as-code/"}, {"id": 18, "title": "Docker", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["cloud", "delivery"], "body": "Packing a program with everything it needs, so that it runs the same on your computer and on the server.", "x": 444.9, "y": 369.9}, {"id": 19, "title": "Docs as code", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["docs", "delivery"], "body": "Keeping documents with the code, and reviewing them in the same way. They stay true for longer.", "x": 472.7, "y": 498.6, "link": "../primers/methods-and-delivery/docs-as-code/"}, {"id": 20, "title": "Domain-driven design", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Building the software around the words that the business uses. Worth it when the business rules are the hard part.", "x": 448.9, "y": 512.3, "link": "../primers/architecture/domain-driven-design/"}, {"id": 21, "title": "DRY", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Don't repeat yourself: keep each fact in one place. Two things that look alike today may still need to change separately.", "x": 545.4, "y": 432.7, "link": "../primers/architecture/design-principles/"}, {"id": 22, "title": "Edge computing for IoT", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["iot", "architecture"], "body": "Doing work near the device and not in the cloud. It's quicker, it uses less data, and it carries on when the connection drops.", "x": 535.9, "y": 461.1, "link": "../primers/iot-and-embedded/edge-computing-for-iot/"}, {"id": 23, "title": "ETSI EN 303 645", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["security", "iot"], "body": "The basic security rules for connected things in the home. Start here: no shared passwords, a way to report faults, and safe updates.", "x": 521.0, "y": 487.0, "link": "../primers/security/etsi-en-303-645/"}, {"id": 24, "title": "Event sourcing", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "data"], "body": "Storing every change, and working out the present from the past. You get a full history, and old events that you must be able to read for ever.", "x": 591.5, "y": 578.8, "link": "../primers/architecture/event-driven-architecture/"}, {"id": 25, "title": "Event storming", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "A workshop where people put what happens in the business on a wall, in order. You find the gaps very quickly.", "x": 501.2, "y": 509.4, "link": "../primers/methods-and-delivery/event-storming/"}, {"id": 26, "title": "Event streaming", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["cloud", "data"], "body": "Keeping a running record of events that many systems can read, and read again. It's a lot to run for a small job.", "x": 477.3, "y": 527.4, "link": "../primers/cloud/kafka-event-streaming/"}, {"id": 27, "title": "Event-driven architecture", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Parts that announce what happened and don't call each other. They're easier to change, but it's harder to follow one request from end to end.", "x": 450.3, "y": 540.2, "link": "../primers/architecture/event-driven-architecture/"}, {"id": 28, "title": "FreeRTOS", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["embedded"], "body": "Small devices that do several things at once. It decides which task runs next. If your device does one thing, a simple loop may be enough.", "x": 511.4, "y": 349.1, "link": "../primers/iot-and-embedded/rtos-and-freertos/"}, {"id": 29, "title": "GCC and Clang", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["embedded"], "body": "Compiling C and C++. Turn the warnings on, and treat each one as a mistake until you've looked at it.", "x": 355.1, "y": 430.1, "link": "../primers/programming-and-tools/static-code-analysis/"}, {"id": 30, "title": "Go", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["cloud"], "body": "Network services and command-line tools. It's small enough to learn in a week, and it builds into one file that you can copy anywhere.", "x": 260.6, "y": 353.4}, {"id": 31, "title": "Google Cloud Platform", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["cloud"], "body": "Running services and storing data without your own servers. Know what each part costs before you depend on it.", "x": 467.1, "y": 297.5, "link": "../primers/cloud/iot-on-google-cloud/"}, {"id": 32, "title": "GraphQL", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["architecture", "data"], "body": "Screens that need data from several places at once. The caller asks for exactly what it wants. For a simple service, REST is less work.", "x": 289.8, "y": 302.7, "link": "../handbook/04-api-design-and-management/"}, {"id": 33, "title": "gRPC", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "cloud"], "body": "Fast calls between your own services, with a strict definition of each one. For outside users, REST is easier to try.", "x": 572.6, "y": 431.7, "link": "../handbook/04-api-design-and-management/"}, {"id": 34, "title": "Hexagonal architecture", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Keeping the important rules away from databases, screens and networks. You can then test them without any of those.", "x": 565.5, "y": 458.4, "link": "../primers/architecture/hexagonal-architecture/"}, {"id": 35, "title": "ISO/IEC 30141", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["iot", "architecture"], "body": "A standard set of words and pictures for describing an IoT system. Helpful when several organisations must agree.", "x": 562.4, "y": 605.6, "link": "../primers/security/iso-30141/"}, {"id": 36, "title": "JSON", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["data"], "body": "Data between programs, when people may need to read it too. If every byte costs battery or money, use something smaller.", "x": 336.4, "y": 267.5, "link": "../primers/apis-and-data/data-formats/"}, {"id": 37, "title": "Kanban", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Showing the work, and limiting how much is in progress. It suits work that arrives when it likes.", "x": 554.3, "y": 483.7, "link": "../primers/methods-and-delivery/scrum-vs-kanban/"}, {"id": 38, "title": "KISS", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Keep it simple. The simplest design that does the job is easier to understand, test and fix.", "x": 539.2, "y": 506.9, "link": "../primers/architecture/design-principles/"}, {"id": 39, "title": "Layered architecture", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Splitting a system into levels, such as screen, rules and data. Everybody understands it, which is a good reason to choose it.", "x": 520.7, "y": 527.4, "link": "../handbook/03-architecture-patterns/"}, {"id": 40, "title": "Lightweight architecture evaluation", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Checking a design in an afternoon by asking what could go wrong. Do it while changing your mind is still cheap.", "x": 499.2, "y": 544.8, "link": "../primers/methods-and-delivery/lightweight-architecture-evaluations/"}, {"id": 41, "title": "Markdown", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["docs"], "body": "Documents that live next to the code. It's plain text, so you can review a change to it like any other.", "x": 208.8, "y": 357.0, "link": "../primers/methods-and-delivery/docs-as-code/"}, {"id": 42, "title": "Mermaid", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["docs"], "body": "Drawing diagrams by typing them, inside a Markdown page. Best for small ones.", "x": 288.6, "y": 450.9, "link": "../primers/programming-and-tools/plantuml-and-mermaid/"}, {"id": 43, "title": "Microservices", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "cloud"], "body": "Separate services that separate teams can release when they like. You pay for it in networks, monitoring and testing, so have a reason.", "x": 475.2, "y": 558.6, "link": "../primers/architecture/modular-monolith-vs-microservices/"}, {"id": 44, "title": "MISRA C", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["embedded"], "body": "Rules for C where a failure could hurt somebody. Each rule comes with its reason, so you can learn from it even if you don't have to follow it.", "x": 449.4, "y": 568.4, "link": "../standards/coding/misra-c/"}, {"id": 45, "title": "MISRA C++", "ring": "assess", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["embedded"], "body": "Rules for C++ where a failure could hurt somebody. The 2023 edition covers modern C++.", "x": 301.5, "y": 136.8, "link": "../guides/misra-c/"}, {"id": 46, "title": "Modular monolith", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "One program with clear walls inside it. A good place to start, because you can split it later if you need to.", "x": 599.4, "y": 432.5, "link": "../primers/architecture/modular-monolith-vs-microservices/"}, {"id": 47, "title": "MQTT", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["iot"], "body": "Messages to and from devices on slow or unreliable networks. A device sends to a broker, and the broker passes it on.", "x": 582.0, "y": 341.9, "link": "../primers/iot-and-embedded/mqtt/"}, {"id": 48, "title": "OAuth 2.0", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["security"], "body": "Letting one program act for you in another, without giving it your password. Use a well-known library and don't write your own.", "x": 592.6, "y": 460.9, "link": "../primers/security/oauth-and-oidc/"}, {"id": 49, "title": "OpenAPI", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["architecture", "docs"], "body": "Describing a web service so that people can read it and tools can use it. You can create documents, tests and client code from it.", "x": 332.9, "y": 502.5, "link": "../primers/apis-and-data/openapi-and-asyncapi/"}, {"id": 50, "title": "OWASP", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["security"], "body": "Free, practical advice on web security. The Top 10 is a good first read.", "x": 581.8, "y": 488.0, "link": "../primers/security/owasp-top-10/"}, {"id": 51, "title": "PEP 8", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "The usual style for Python. Let a tool apply it, and stop talking about it.", "x": 567.2, "y": 513.3, "link": "../standards/coding/python/"}, {"id": 52, "title": "PlantUML", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["docs"], "body": "Drawing diagrams by typing them, when Mermaid runs out. It knows far more kinds.", "x": 218.0, "y": 458.1, "link": "../primers/programming-and-tools/plantuml-and-mermaid/"}, {"id": 53, "title": "Protocol Buffers", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["data", "embedded"], "body": "Small, strict messages between services or from devices. Both ends share one definition. You can't read the bytes by eye, so plan how you'll debug.", "x": 226.2, "y": 309.5, "link": "../standards/connected-devices/constrained-binary-payloads/"}, {"id": 54, "title": "Python", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["delivery"], "body": "Scripts, tests, data work and tools. It's quick to write and easy to read, but it's the wrong choice for tight timing.", "x": 255.1, "y": 268.0, "link": "../standards/coding/python/"}, {"id": 55, "title": "REST", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "cloud"], "body": "Web services that anybody can call and understand. The normal choice unless you have a reason to do something else.", "x": 549.1, "y": 536.3, "link": "../primers/apis-and-data/rest-apis/"}, {"id": 56, "title": "RFC 9457", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "data"], "body": "One standard shape for the errors that a web service returns. It's a small change, and callers will thank you.", "x": 493.6, "y": 644.7, "link": "../standards/design-and-interfaces/api-design/"}, {"id": 57, "title": "rRPC", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Remote calls that can send results back as they arrive, not all at the end. Look first at what gRPC streaming already gives you.", "x": 697.5, "y": 438.8}, {"id": 58, "title": "Rust", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["embedded", "security"], "body": "Code that must be fast and must not corrupt memory. The compiler catches mistakes that C lets through. Allow time to learn it.", "x": 293.7, "y": 235.3, "link": "../primers/programming-and-tools/rust-for-systems/"}, {"id": 59, "title": "Scrum", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Working in fixed blocks of up to a month, with a goal for each. It helps a new team to find a rhythm.", "x": 527.9, "y": 556.3, "link": "../primers/methods-and-delivery/scrum-vs-kanban/"}, {"id": 60, "title": "SEI ATAM", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "A thorough way to test a design against what matters most, and to see what you give up. It takes days, so save it for the big decisions.", "x": 675.4, "y": 518.9, "link": "../primers/methods-and-delivery/lightweight-architecture-evaluations/"}, {"id": 61, "title": "SEI CBAM", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Adds money to ATAM: what each design choice would cost, and what it would be worth.", "x": 632.2, "y": 590.0}, {"id": 62, "title": "Serverless", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["cloud"], "body": "Work that comes in bursts. You pay when it runs, and nothing when it doesn't. For steady, heavy work, a server is often cheaper.", "x": 541.3, "y": 271.5, "link": "../primers/cloud/serverless-computing/"}, {"id": 63, "title": "Service-oriented architecture", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "Large, shared services for a whole organisation. You'll meet it in older systems, and it helps to know why it was built that way.", "x": 603.6, "y": 620.3}, {"id": 64, "title": "SQLite", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["data", "embedded"], "body": "A real database in one file, with nothing to install or look after. Good for devices, desktop tools and tests.", "x": 258.7, "y": 528.5}, {"id": 65, "title": "Structurizr", "ring": "assess", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["architecture", "docs"], "body": "Describing a system once, and getting all its C4 diagrams from that. They can't disagree with each other.", "x": 301.5, "y": 663.2, "link": "../guides/architecture-and-design/c4-model/06-structurizr-dsl-reference/"}, {"id": 66, "title": "TOGAF", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "A way of managing architecture across a whole organisation. It's large. Take the parts that solve a problem you have.", "x": 504.0, "y": 573.2, "link": "../handbook/01-introduction-to-architecture/"}, {"id": 67, "title": "UML", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture", "docs"], "body": "An agreed set of diagram shapes. Sequence and state diagrams are the ones most worth knowing.", "x": 478.0, "y": 586.3, "link": "../primers/programming-and-tools/plantuml-and-mermaid/"}, {"id": 68, "title": "V-model", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery", "embedded"], "body": "Pairing each design step with a test step. Common where safety must be proved.", "x": 535.3, "y": 667.8, "link": "../primers/methods-and-delivery/sdlc-models/"}, {"id": 69, "title": "Visual Studio Code", "ring": "adopt", "quadrant": "tools-and-utilities", "quadrant_name": "Tools and utilities", "tags": ["delivery"], "body": "Editing almost anything. There's an extension for most jobs, so install the few you need.", "x": 324.9, "y": 575.6}, {"id": 70, "title": "Waterfall", "ring": "hold", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["delivery"], "body": "Finishing each stage before the next one starts. You find out whether you were right at the end, when it costs the most to change.", "x": 596.8, "y": 666.1, "link": "../primers/methods-and-delivery/sdlc-models/"}, {"id": 71, "title": "YAGNI", "ring": "adopt", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "You aren't going to need it. Build it when you do, because by then you'll know what it should be.", "x": 450.3, "y": 595.6, "link": "../primers/architecture/design-principles/"}, {"id": 72, "title": "YAML", "ring": "adopt", "quadrant": "languages-and-frameworks", "quadrant_name": "Languages and frameworks", "tags": ["data", "delivery"], "body": "Settings that people write by hand. Watch the spaces, and put quotes round anything that could be read as a number or as yes or no.", "x": 339.4, "y": 213.6, "link": "../primers/apis-and-data/data-formats/"}, {"id": 73, "title": "Yocto Project", "ring": "adopt", "quadrant": "platforms-and-operations", "quadrant_name": "Platforms and operations", "tags": ["embedded"], "body": "Building your own Linux for a device, with only the parts you need. It's powerful and slow to learn.", "x": 475.1, "y": 224.4}, {"id": 74, "title": "Zachman Framework", "ring": "assess", "quadrant": "methods-and-patterns", "quadrant_name": "Methods and patterns", "tags": ["architecture"], "body": "A grid of questions about an organisation: what, how, where, who, when and why. Good for finding what nobody has thought about.", "x": 456.6, "y": 694.6, "link": "../handbook/01-introduction-to-architecture/"}];
/* radar.py: data end */

  function isDarkMode() {
    return document.body.getAttribute('data-md-color-scheme') === 'slate';
  }

  const ringStyles = {
    'adopt': { color: 'var(--nt-p-mint-ink)', bg: 'var(--nt-p-mint-bg)', border: 'var(--nt-p-mint)', label: 'Adopt' },
    'trial': { color: 'var(--nt-p-sky-ink)', bg: 'var(--nt-p-sky-bg)', border: 'var(--nt-p-sky)', label: 'Trial' },
    'assess': { color: 'var(--nt-p-peach-ink)', bg: 'var(--nt-p-peach-bg)', border: 'var(--nt-p-peach)', label: 'Assess' },
    'hold': { color: 'var(--nt-p-rose-ink)', bg: 'var(--nt-p-rose-bg)', border: 'var(--nt-p-rose)', label: 'Hold' }
  };

  let activeRing = 'all';
  let activeQuad = 'all';
  let activeTag = 'all';
  let searchTerm = '';

  function init() {
    setupModalEvents();
    setupFilterEvents();
    setupMobileTabs();
    renderCardsGrid();
    setupBlipEvents();
    applyFilters();
    setupThemeObserver();
  }

  function setupMobileTabs() {
    const tabCanvas = document.getElementById('tab-canvas-btn');
    const tabList = document.getElementById('tab-list-btn');
    const canvasPanel = document.getElementById('radar-canvas-panel');
    const listPanel = document.getElementById('radar-list-panel');

    if (tabCanvas && tabList && canvasPanel && listPanel) {
      tabCanvas.addEventListener('click', function() {
        tabCanvas.classList.add('active-tab');
        tabList.classList.remove('active-tab');
        canvasPanel.classList.remove('mobile-hidden');
        listPanel.classList.remove('mobile-visible-only');
      });

      tabList.addEventListener('click', function() {
        tabList.classList.add('active-tab');
        tabCanvas.classList.remove('active-tab');
        canvasPanel.classList.add('mobile-hidden');
        listPanel.classList.add('mobile-visible-only');
        listPanel.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }
  }

  // Open modal with blip data
  window.openRadarModal = function(blipId) {
    const blip = blipsData.find(b => b.id === blipId);
    if (!blip) return;

    const overlay = document.getElementById('radar-modal-overlay');
    const modalId = document.getElementById('modal-id');
    const modalTitle = document.getElementById('modal-title');
    const modalRingBadge = document.getElementById('modal-ring-badge');
    const modalQuadrant = document.getElementById('modal-quadrant');
    const modalTags = document.getElementById('modal-tags');
    const modalBodyText = document.getElementById('modal-body-text');
    const modalLinkContainer = document.getElementById('modal-link-container');
    const style = ringStyles[blip.ring];

    modalId.textContent = blip.id;
    modalId.style.background = style.color;
    modalTitle.textContent = blip.title;
    
    modalRingBadge.textContent = style.label;
    modalRingBadge.style.color = style.color;
    modalRingBadge.style.background = style.bg;
    modalRingBadge.style.border = '1px solid ' + style.border;

    modalQuadrant.textContent = blip.quadrant_name;

    // Tags
    modalTags.innerHTML = '';
    if (blip.tags && blip.tags.length > 0) {
      blip.tags.forEach(t => {
        const span = document.createElement('span');
        span.className = 'modal-tag-chip';
        span.textContent = '' + t;
        modalTags.appendChild(span);
      });
    }

    // Body paragraphs
    const paras = blip.body.split(/\n\n+/);
    modalBodyText.innerHTML = paras.map(p => '<p>' + escapeHtml(p) + '</p>').join('');

    // Guideline reference link
    modalLinkContainer.innerHTML = '';
    if (blip.link) {
      const a = document.createElement('a');
      a.href = blip.link;
      a.className = 'modal-guideline-link';
      a.innerHTML = 'Read more &rarr;';
      modalLinkContainer.appendChild(a);
    }

    overlay.style.display = 'flex';
    document.body.style.overflow = 'hidden'; // Prevent background scrolling on mobile
  };

  function closeModal() {
    const overlay = document.getElementById('radar-modal-overlay');
    if (overlay) overlay.style.display = 'none';
    document.body.style.overflow = '';
  }

  function setupModalEvents() {
    const overlay = document.getElementById('radar-modal-overlay');
    const closeBtn = document.getElementById('modal-close-btn');
    const dismissBtn = document.getElementById('modal-dismiss-btn');

    if (closeBtn) closeBtn.onclick = closeModal;
    if (dismissBtn) dismissBtn.onclick = closeModal;
    if (overlay) {
      overlay.onclick = function(e) {
        if (e.target === overlay) closeModal();
      };
    }
    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') closeModal();
    });
  }

  function setupFilterEvents() {
    const searchInput = document.getElementById('radar-search');
    if (searchInput) {
      searchInput.oninput = function() {
        searchTerm = searchInput.value.toLowerCase().trim();
        applyFilters();
      };
    }

    const quadSelect = document.getElementById('radar-quad-select');
    if (quadSelect) {
      quadSelect.onchange = function() {
        activeQuad = quadSelect.value;
        applyFilters();
      };
    }

    const ringBtns = document.querySelectorAll('.ring-filter-btn');
    ringBtns.forEach(btn => {
      btn.onclick = function() {
        activeRing = btn.getAttribute('data-ring');
        ringBtns.forEach(b => {
          b.classList.remove('active-ring-btn');
          b.style.background = '';
          b.style.color = '';
          b.style.borderColor = '';
        });
        btn.classList.add('active-ring-btn');
        const st = ringStyles[activeRing];
        if (st) {
          btn.style.background = st.bg;
          btn.style.color = st.color;
          btn.style.borderColor = st.border;
        } else {
          btn.style.background = 'var(--nt-accent)';
          btn.style.color = 'var(--nt-on-accent)';
          btn.style.borderColor = 'var(--nt-accent)';
        }
        applyFilters();
      };
    });
  }

  function setupBlipEvents() {
    blipsData.forEach(b => {
      const el = document.getElementById('blip-' + b.id);
      if (el) {
        // Tap / Click handler
        el.onclick = function(e) {
          e.preventDefault();
          window.openRadarModal(b.id);
        };
        el.onmouseenter = function() {
          el.setAttribute('transform', 'scale(1.3) translate(' + (-b.x * 0.3 / 1.3) + ',' + (-b.y * 0.3 / 1.3) + ')');
        };
        el.onmouseleave = function() {
          el.removeAttribute('transform');
        };
      }
    });
  }

  function applyFilters() {
    blipsData.forEach(b => {
      let matches = true;

      if (activeRing !== 'all' && b.ring !== activeRing) matches = false;
      if (activeQuad !== 'all' && b.quadrant !== activeQuad) matches = false;
      if (activeTag !== 'all') {
        const hasTag = b.tags && b.tags.some(t => {
          return t === activeTag;
        });
        if (!hasTag) matches = false;
      }

      if (searchTerm) {
        const titleMatch = b.title.toLowerCase().includes(searchTerm);
        const tagsMatch = b.tags && b.tags.some(t => t.toLowerCase().includes(searchTerm));
        const bodyMatch = b.body.toLowerCase().includes(searchTerm);
        if (!titleMatch && !tagsMatch && !bodyMatch) matches = false;
      }

      const blipEl = document.getElementById('blip-' + b.id);
      if (blipEl) {
        blipEl.style.opacity = matches ? '1' : '0.12';
        blipEl.style.pointerEvents = matches ? 'auto' : 'none';
      }

      const itemEl = document.getElementById('radar-item-' + b.id);
      if (itemEl) {
        itemEl.style.display = matches ? 'flex' : 'none';
      }
    });
  }

  function renderCardsGrid() {
    const grid = document.getElementById('radar-cards-grid');
    if (!grid) return;
    grid.innerHTML = '';

    const quads = [
      { key: 'languages-and-frameworks', name: 'Languages and frameworks' },
      { key: 'platforms-and-operations', name: 'Platforms and operations' },
      { key: 'tools-and-utilities', name: 'Tools and utilities' },
      { key: 'methods-and-patterns', name: 'Methods and patterns' }
    ];

    quads.forEach(q => {
      const qBlips = blipsData.filter(b => b.quadrant === q.key);
      const colDiv = document.createElement('div');
      colDiv.className = 'radar-quad-col';

      const title = document.createElement('h3');
      title.className = 'radar-quad-col-title';
      title.textContent = q.name + ' (' + qBlips.length + ')';
      colDiv.appendChild(title);

      const listDiv = document.createElement('div');
      listDiv.className = 'radar-quad-col-list';

      qBlips.forEach(b => {
        const item = document.createElement('div');
        item.id = 'radar-item-' + b.id;
        item.className = 'radar-blip-item-card';
        const style = ringStyles[b.ring];
        const ringBg = style.bg;
        const ringColor = style.color;
        item.innerHTML = '<div class="blip-item-left">' +
          '<span class="blip-item-num" style="background: ' + style.color + ';">' + b.id + '</span>' +
          '<span class="blip-item-title">' + escapeHtml(b.title) + '</span>' +
          '</div>' +
          '<span class="blip-item-ring" style="color: ' + ringColor + '; background: ' + ringBg + ';">' + b.ring + '</span>';

        item.onmouseenter = function() {
          item.classList.add('blip-hovered');
          const blipSvg = document.getElementById('blip-' + b.id);
          if (blipSvg) blipSvg.setAttribute('transform', 'scale(1.4) translate(' + (-b.x * 0.4 / 1.4) + ',' + (-b.y * 0.4 / 1.4) + ')');
        };
        item.onmouseleave = function() {
          item.classList.remove('blip-hovered');
          const blipSvg = document.getElementById('blip-' + b.id);
          if (blipSvg) blipSvg.removeAttribute('transform');
        };
        item.onclick = function() {
          window.openRadarModal(b.id);
        };

        listDiv.appendChild(item);
      });

      colDiv.appendChild(listDiv);
      grid.appendChild(colDiv);
    });
  }

  function setupThemeObserver() {
    const observer = new MutationObserver(function(mutations) {
      for (const m of mutations) {
        if (m.attributeName === 'data-md-color-scheme') {
          renderCardsGrid();
          const ringBtns = document.querySelectorAll('.ring-filter-btn');
          ringBtns.forEach(b => {
            if (b.classList.contains('active-ring-btn')) {
              const r = b.getAttribute('data-ring');
              const st = ringStyles[r];
              if (st) {
                b.style.background = st.bg;
                b.style.color = st.color;
                b.style.borderColor = st.border;
              } else {
                b.style.background = 'var(--nt-accent)';
                b.style.color = 'var(--nt-on-accent)';
                b.style.borderColor = 'var(--nt-accent)';
              }
            } else {
              b.style.background = '';
              b.style.color = '';
              b.style.borderColor = '';
            }
          });
          break;
        }
      }
    });
    observer.observe(document.body, { attributes: true });
  }

  function escapeHtml(str) {
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
</script>

<style>
/* Radar Mobile & Desktop Responsive Styles */
.radar-app-root {
  margin: 1.5rem 0;
  font-family: inherit;
}

.radar-mobile-switcher {
  display: none;
  justify-content: center;
  gap: 8px;
  margin-bottom: 1rem;
}

.mobile-tab-btn {
  flex: 1;
  max-width: 200px;
  padding: 8px 14px;
  font-size: 0.85rem;
  font-weight: 700;
  border-radius: 8px;
  border: 1px solid var(--nt-border-strong);
  background: var(--nt-subtle);
  color: var(--nt-muted);
  cursor: pointer;
  min-height: 44px;
  touch-action: manipulation;
}

.mobile-tab-btn.active-tab {
  background: var(--nt-accent);
  color: var(--nt-on-accent);
  border-color: var(--nt-accent);
}

.radar-toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
  padding: 12px 16px;
  background: var(--nt-subtle);
  border: 1px solid var(--nt-border);
  border-radius: 10px;
}

.radar-search-box {
  flex: 1 1 240px;
  min-width: 200px;
}

.radar-search-box input {
  width: 100%;
  padding: 9px 14px;
  border: 1px solid var(--nt-border-strong);
  border-radius: 6px;
  font-size: 0.9rem;
  outline: none;
  min-height: 42px;
  box-sizing: border-box;
}

.radar-quad-filter {
  display: flex;
  align-items: center;
  gap: 6px;
}

.radar-label {
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--nt-muted);
  text-transform: uppercase;
}

.radar-quad-filter select {
  padding: 8px 12px;
  border: 1px solid var(--nt-border-strong);
  border-radius: 6px;
  font-size: 0.85rem;
  background: var(--nt-surface);
  cursor: pointer;
  min-height: 42px;
}

.radar-ring-filter {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.ring-btn-group {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.ring-filter-btn {
  padding: 6px 12px;
  border-radius: 6px;
  border: 1px solid var(--nt-border-strong);
  background: var(--nt-subtle);
  color: var(--nt-text);
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  min-height: 38px;
  touch-action: manipulation;
}

.radar-tag-filter {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  width: 100%;
  margin-top: 6px;
  padding-top: 8px;
  border-top: 1px dashed var(--nt-border);
}


.tag-btn-group {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.tag-filter-chip {
  padding: 4px 10px;
  font-size: 0.78rem;
  font-weight: 600;
  border-radius: 12px;
  border: 1px solid var(--nt-border-strong);
  background: var(--nt-subtle);
  color: var(--nt-muted);
  cursor: pointer;
  transition: all 0.15s ease;
  touch-action: manipulation;
  min-height: 32px;
}

.tag-filter-chip:hover {
  background: var(--nt-inset);
  color: var(--nt-text);
}

.tag-filter-chip.active-tag-chip {
  background: var(--nt-accent);
  color: var(--nt-on-accent);
  border-color: var(--nt-accent);
}




.radar-canvas-card {
  position: relative;
  width: 100%;
  max-width: 820px;
  margin: 0 auto;
  text-align: center;
  border-radius: 12px;
  background: var(--nt-surface);
  border: 1px solid var(--nt-border);
  box-shadow: 0 4px 16px rgba(0,0,0,0.06);
  padding: 10px;
  box-sizing: border-box;
}

.radar-svg-container {
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
  overflow: hidden;
  position: relative;
}

.radar-svg-container svg {
  width: 100%;
  max-width: 800px;
  height: auto;
  aspect-ratio: 1 / 1;
  display: block;
  margin: 0 auto;
}

.radar-hint-note {
  font-size: 0.85rem;
  color: var(--nt-muted);
  margin-top: 8px;
}

.radar-blip {
  transition: transform 0.15s ease-out, opacity 0.2s ease;
  touch-action: manipulation;
}

.radar-blip:hover circle:not(.touch-target) {
  stroke-width: 2.5;
  stroke: var(--nt-accent-2);
}

/* Modal Popup */
.radar-modal-backdrop {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(15, 23, 42, 0.65);
  backdrop-filter: blur(4px);
  z-index: 99999;
  align-items: center;
  justify-content: center;
  padding: 16px;
  box-sizing: border-box;
}

.radar-modal-container {
  background: var(--nt-surface);
  width: 100%;
  max-width: 600px;
  max-height: 85vh;
  border-radius: 14px;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  animation: radarFadeIn 0.2s ease-out;
}

.radar-modal-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 18px 22px;
  border-bottom: 1px solid var(--nt-border);
  background: var(--nt-subtle);
}

.modal-id-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--nt-accent);
  color: var(--nt-on-accent);
  font-weight: 800;
  font-size: 0.85rem;
}

.modal-title-text {
  margin: 0;
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--nt-text);
}

.modal-meta-row {
  margin-top: 8px;
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.modal-ring-chip {
  font-size: 0.75rem;
  font-weight: 800;
  text-transform: uppercase;
  padding: 3px 10px;
  border-radius: 12px;
  letter-spacing: 0.5px;
}

.modal-quadrant-text {
  font-size: 0.8rem;
  color: var(--nt-muted);
  font-weight: 600;
}

.modal-close-button {
  background: transparent;
  border: none;
  font-size: 1.8rem;
  color: var(--nt-muted);
  cursor: pointer;
  min-width: 44px;
  min-height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  line-height: 1;
}

.radar-modal-body {
  padding: 20px 22px;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  flex: 1;
}

.modal-tags-container {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}

.modal-tag-chip {
  background: var(--nt-subtle);
  color: var(--nt-muted);
  font-size: 0.75rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 4px;
  font-family: monospace;
}

.modal-body-content {
  font-size: 0.95rem;
  line-height: 1.65;
  color: var(--nt-text);
}

.modal-body-content p {
  margin: 0 0 12px 0;
}

.radar-modal-footer {
  padding: 14px 22px;
  border-top: 1px solid var(--nt-border);
  background: var(--nt-subtle);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}

.modal-guideline-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--nt-accent);
  font-weight: 700;
  font-size: 0.85rem;
  text-decoration: none;
}

.modal-dismiss-btn {
  padding: 8px 18px;
  border: 1px solid var(--nt-border-strong);
  border-radius: 6px;
  background: var(--nt-surface);
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--nt-text);
  cursor: pointer;
  min-height: 38px;
  touch-action: manipulation;
}

/* Quadrant Lists Grid */
.radar-list-container {
  margin-top: 2rem;
}

.radar-list-title {
  font-size: 1.3rem;
  font-weight: 700;
  margin-bottom: 1rem;
  color: var(--nt-accent);
}

.radar-cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
}

.radar-quad-col {
  background: var(--nt-subtle);
  border: 1px solid var(--nt-border);
  border-radius: 10px;
  padding: 14px;
  display: flex;
  flex-direction: column;
}

.radar-quad-col-title {
  margin: 0 0 10px 0;
  font-size: 1rem;
  font-weight: 700;
  color: var(--nt-accent);
  border-bottom: 2px solid var(--nt-border-strong);
  padding-bottom: 6px;
}

.radar-quad-col-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
  overflow-y: auto;
  max-height: 420px;
  -webkit-overflow-scrolling: touch;
}

.radar-blip-item-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 12px;
  background: var(--nt-surface);
  border: 1px solid var(--nt-border);
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.15s ease;
  min-height: 46px;
  box-sizing: border-box;
  touch-action: manipulation;
}

.radar-blip-item-card.blip-hovered {
  border-color: var(--nt-accent);
  background: var(--nt-subtle);
}

.blip-item-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.blip-item-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 50%;
  color: var(--nt-surface);
  font-size: 0.75rem;
  font-weight: bold;
}

.blip-item-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--nt-text);
}

.blip-item-ring {
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  padding: 2px 8px;
  border-radius: 10px;
}

/* Mobile Media Queries */
@media (max-width: 768px) {
  .radar-mobile-switcher {
    display: flex;
  }
  .radar-toolbar {
    flex-direction: column;
    align-items: stretch;
    gap: 10px;
  }
  .radar-search-box {
    width: 100%;
  }
  .radar-quad-filter {
    width: 100%;
    justify-content: space-between;
  }
  .radar-quad-filter select {
    flex: 1;
  }
  .radar-ring-filter {
    width: 100%;
    justify-content: space-between;
  }
  .ring-btn-group {
    flex: 1;
    justify-content: space-between;
  }
  .ring-filter-btn {
    flex: 1;
    text-align: center;
    padding: 6px 4px;
    font-size: 0.75rem;
  }
  .mobile-hidden {
    display: none !important;
  }
  .mobile-visible-only {
    display: block !important;
  }
  #radar-modal-overlay {
    padding: 10px;
    align-items: flex-end;
  }
  #radar-modal-card {
    max-height: 90vh;
    border-radius: 16px 16px 0 0;
  }
  .modal-title-text {
    font-size: 1.15rem;
  }
  .radar-modal-footer {
    flex-direction: column;
    align-items: stretch;
  }
  .modal-dismiss-btn {
    width: 100%;
  }
}

@keyframes radarFadeIn {
  from { opacity: 0; transform: scale(0.96); }
  to { opacity: 1; transform: scale(1); }
}

/* --- Dark Mode (Slate Palette) Adaptive Styling --- */
.radar-svg-bg {
  fill: var(--nt-surface);
  transition: fill 0.3s ease;
}
.radar-grid-line {
  stroke: var(--nt-border-strong);
  transition: stroke 0.3s ease;
}
.radar-quad-title {
  fill: var(--nt-text);
  transition: fill 0.3s ease;
}
.radar-ring-label.ring-adopt { fill: var(--nt-p-mint-ink); }
.radar-ring-label.ring-trial { fill: var(--nt-p-sky-ink); }
.radar-ring-label.ring-assess { fill: var(--nt-p-peach-ink); }
.radar-ring-label.ring-hold { fill: var(--nt-p-rose-ink); }



/* Modal Slate Dark Theme */
</style>
