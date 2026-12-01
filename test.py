# print("tes")
# print("kon")
# print('tol')
# print('Hhhhhhhhhhhhhhhhhhhhh')
# print("bang")

mobile_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 844" width="390" height="844" style="background-color: #f8fafc; font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
  <defs>
    <style>
      .text-bold { font-weight: 700; }
      .text-semibold { font-weight: 600; }
      .text-medium { font-weight: 500; }
      .card-shadow { filter: drop-shadow(0 4px 12px rgba(15, 23, 42, 0.04)); }
    </style>
    <linearGradient id="primary-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0d6e6e" />
      <stop offset="100%" stop-color="#115e59" />
    </linearGradient>
  </defs>

  <!-- Mobile Screen Container -->
  <rect x="0" y="0" width="390" height="844" fill="#f4f6f9"/>

  <!-- Status Bar -->
  <g transform="translate(0, 0)">
    <text x="28" y="30" font-size="14" font-weight="700" fill="#0f172a">09:41</text>
    <!-- Wifi, Cellular, Battery Icons -->
    <g transform="translate(300, 18)" fill="#0f172a">
      <!-- Signal -->
      <rect x="0" y="8" width="3" height="4" rx="0.5"/>
      <rect x="5" y="6" width="3" height="6" rx="0.5"/>
      <rect x="10" y="3" width="3" height="9" rx="0.5"/>
      <rect x="15" y="0" width="3" height="12" rx="0.5"/>
      <!-- Wifi -->
      <path d="M28 2 C24 2, 21 4, 19 6 L28 14 L37 6 C35 4, 32 2, 28 2 Z" fill-opacity="0.9"/>
      <!-- Battery -->
      <rect x="42" y="2" width="22" height="11" rx="3" stroke="#0f172a" stroke-width="1.5" fill="none"/>
      <rect x="44" y="4" width="14" height="7" rx="1.5"/>
      <path d="M65 5.5 C65.8 5.5, 66.5 6.2, 66.5 7 C66.5 7.8, 65.8 8.5, 65 8.5 Z"/>
    </g>
  </g>

  <!-- Header Admin -->
  <g transform="translate(20, 52)">
    <text x="0" y="14" font-size="11" font-weight="700" fill="#0d6e6e" letter-spacing="0.8">PORTAL HR &amp; ADMIN</text>
    <text x="0" y="38" font-size="20" font-weight="800" fill="#0f172a" letter-spacing="-0.3">Manajemen Pengajuan</text>
    <text x="0" y="56" font-size="12" font-weight="500" fill="#64748b">Kelola Izin &amp; Cuti Karyawan</text>

    <!-- Filter / Export Button Top Right -->
    <g transform="translate(262, 10)">
      <rect x="0" y="0" width="88" height="36" rx="18" fill="#e0f2fe"/>
      <path d="M16 18V12M16 12L12 16M16 12L20 16" stroke="#0284c7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="10" y1="22" x2="22" y2="22" stroke="#0284c7" stroke-width="2" stroke-linecap="round"/>
      <text x="30" y="22" font-size="12" font-weight="700" fill="#0284c7">Export</text>
    </g>
  </g>

  <!-- Metric Summary Cards -->
  <g transform="translate(20, 130)">
    <text x="0" y="0" font-size="13" font-weight="700" fill="#1e293b">Ringkasan Pengajuan</text>
    <text x="250" y="0" font-size="11" font-weight="500" fill="#94a3b8">Update 09:41 WIB</text>

    <!-- Grid 2x2 Cards -->
    <!-- Card 1: Perlu Review -->
    <g transform="translate(0, 12)">
      <rect x="0" y="0" width="165" height="72" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1" class="card-shadow"/>
      <rect x="12" y="12" width="32" height="32" rx="10" fill="#fef3c7"/>
      <!-- Icon Clock/Alert -->
      <circle cx="28" cy="28" r="6" stroke="#d97706" stroke-width="2" fill="none"/>
      <path d="M28 25V28L30 30" stroke="#d97706" stroke-width="2" stroke-linecap="round"/>
      
      <text x="52" y="28" font-size="11" font-weight="600" fill="#64748b">Perlu Review</text>
      <text x="52" y="48" font-size="18" font-weight="800" fill="#d97706">5 <tspan font-size="11" font-weight="600" fill="#b45309">Berkas</tspan></text>
    </g>

    <!-- Card 2: Disetujui -->
    <g transform="translate(185, 12)">
      <rect x="0" y="0" width="165" height="72" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1" class="card-shadow"/>
      <rect x="12" y="12" width="32" height="32" rx="10" fill="#e6f4f3"/>
      <!-- Icon Check -->
      <path d="M22 28L26 32L34 24" stroke="#0d6e6e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      
      <text x="52" y="28" font-size="11" font-weight="600" fill="#64748b">Disetujui (Okt)</text>
      <text x="52" y="48" font-size="18" font-weight="800" fill="#0d6e6e">48 <tspan font-size="11" font-weight="600" fill="#0d6e6e">Izin</tspan></text>
    </g>
  </g>

  <!-- Search & Category Filters -->
  <g transform="translate(20, 238)">
    <!-- Search Bar -->
    <rect x="0" y="0" width="350" height="42" rx="21" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
    <circle cx="24" cy="21" r="6" stroke="#94a3b8" stroke-width="1.8" fill="none"/>
    <line x1="28" y1="25" x2="33" y2="30" stroke="#94a3b8" stroke-width="1.8" stroke-linecap="round"/>
    <text x="42" y="25" font-size="12" fill="#94a3b8">Cari nama atau NIP karyawan...</text>

    <!-- Filter Pills (Sync with User App Categories) -->
    <g transform="translate(0, 54)">
      <!-- All -->
      <rect x="0" y="0" width="82" height="32" rx="16" fill="#0d6e6e"/>
      <text x="41" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">Semua (5)</text>

      <!-- Cuti Tahunan -->
      <rect x="88" y="0" width="102" height="32" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
      <text x="139" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Cuti Tahunan</text>

      <!-- Izin Sakit -->
      <rect x="196" y="0" width="84" height="32" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
      <text x="238" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Izin Sakit</text>

      <!-- Tugas Luar -->
      <rect x="286" y="0" width="64" height="32" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
      <text x="318" y="20" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">WFH</text>
    </g>
  </g>

  <!-- Daftar Pengajuan List Header -->
  <g transform="translate(20, 342)">
    <text x="0" y="0" font-size="14" font-weight="700" fill="#0f172a">Daftar Pengajuan Masuk</text>
    <rect x="180" y="-12" width="62" height="18" rx="9" fill="#fef3c7"/>
    <text x="211" y="0" text-anchor="middle" font-size="10" font-weight="700" fill="#b45309">5 Pending</text>

    <!-- ITEM CARD 1 (Pending Review - Andi Pratama) -->
    <g transform="translate(0, 12)">
      <rect x="0" y="0" width="350" height="200" rx="18" fill="#ffffff" stroke="#ccfbf1" stroke-width="1.5" class="card-shadow"/>

      <!-- User Header -->
      <g transform="translate(16, 16)">
        <circle cx="20" cy="20" r="18" fill="#0d6e6e"/>
        <text x="20" y="25" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">AP</text>
        
        <text x="48" y="16" font-size="13" font-weight="700" fill="#0f172a">Andi Pratama</text>
        <text x="48" y="30" font-size="11" font-weight="500" fill="#64748b">UI/UX Designer • NIP 84920</text>

        <!-- Status Tag -->
        <rect x="236" y="0" width="82" height="22" rx="11" fill="#fef3c7"/>
        <text x="277" y="15" text-anchor="middle" font-size="10" font-weight="700" fill="#b45309">⏳ Review Mgr</text>
      </g>

      <line x1="16" y1="64" x2="334" y2="64" stroke="#f1f5f9" stroke-width="1"/>

      <!-- Request Details Section -->
      <g transform="translate(16, 76)">
        <!-- Kategori & Durasi Badge -->
        <rect x="0" y="0" width="96" height="22" rx="11" fill="#0d6e6e"/>
        <text x="48" y="15" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">🌴 Cuti Tahunan</text>

        <rect x="104" y="0" width="102" height="22" rx="11" fill="#e6f4f3"/>
        <text x="155" y="15" text-anchor="middle" font-size="10" font-weight="700" fill="#0d6e6e">⏱ Durasi: 2 Hari</text>

        <!-- Date & Reason -->
        <text x="0" y="40" font-size="11" font-weight="700" fill="#334155">📅 Periode: <tspan font-weight="600" fill="#0f172a">28 Okt 2024 - 29 Okt 2024</tspan></text>
        <text x="0" y="58" font-size="11" fill="#64748b">Alasan: <tspan font-weight="500" fill="#334155">Acara keluarga di luar kota...</tspan></text>
        <text x="0" y="74" font-size="10" font-weight="600" fill="#0d6e6e">📎 Surat_Undangan_Keluarga.pdf</text>
      </g>

      <!-- Action Buttons (Approve / Reject) -->
      <g transform="translate(16, 162)">
        <!-- Reject Button -->
        <rect x="0" y="0" width="152" height="30" rx="15" fill="#fee2e2"/>
        <text x="76" y="19" text-anchor="middle" font-size="11" font-weight="700" fill="#dc2626">✕ Tolak</text>

        <!-- Approve Button -->
        <rect x="166" y="0" width="152" height="30" rx="15" fill="#0d6e6e"/>
        <text x="242" y="19" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">✓ Setujui</text>
      </g>
    </g>

    <!-- ITEM CARD 2 (Approved - Dimas Pratama) -->
    <g transform="translate(0, 226)">
      <rect x="0" y="0" width="350" height="120" rx="18" fill="#ffffff" stroke="#e2e8f0" stroke-width="1" class="card-shadow"/>

      <g transform="translate(16, 16)">
        <circle cx="20" cy="20" r="18" fill="#0284c7"/>
        <text x="20" y="25" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">DP</text>
        
        <text x="48" y="16" font-size="13" font-weight="700" fill="#0f172a">Dimas Pratama</text>
        <text x="48" y="30" font-size="11" font-weight="500" fill="#64748b">Frontend Engineer • NIP 81204</text>

        <rect x="230" y="0" width="88" height="22" rx="11" fill="#e6f4f3"/>
        <text x="274" y="15" text-anchor="middle" font-size="10" font-weight="700" fill="#0d6e6e">✓ Disetujui HR</text>
      </g>

      <line x1="16" y1="62" x2="334" y2="62" stroke="#f1f5f9" stroke-width="1"/>

      <g transform="translate(16, 74)">
        <rect x="0" y="0" width="118" height="22" rx="11" fill="#edf2ff"/>
        <text x="59" y="15" text-anchor="middle" font-size="10" font-weight="600" fill="#1e40af">🌴 Cuti (24 - 25 Okt)</text>
        
        <text x="130" y="15" font-size="11" font-weight="600" fill="#64748b">Durasi: 2 Hari Kerja</text>
      </g>
    </g>
  </g>

  <!-- Bottom Navigation Bar (UPDATED: Only Dashboard & Profil) -->
  <g transform="translate(0, 764)">
    <rect x="0" y="0" width="390" height="80" fill="#ffffff"/>
    <line x1="0" y1="0" x2="390" y2="0" stroke="#f1f5f9" stroke-width="1"/>

    <!-- NAV ITEM 1: Dashboard (ACTIVE) -->
    <g transform="translate(85, 12)">
      <!-- Active Pill Highlight -->
      <rect x="-24" y="0" width="72" height="34" rx="17" fill="#e6f4f3"/>
      <!-- Home/Dashboard Icon -->
      <path d="M12 8L4 14V24H9V18H15V24H20V14L12 8Z" stroke="#0d6e6e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <text x="12" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0d6e6e">Dashboard</text>
    </g>

    <!-- NAV ITEM 2: Profil (INACTIVE) -->
    <g transform="translate(280, 12)">
      <!-- User/Profile Icon -->
      <path d="M12 12C14.7614 12 17 9.76142 17 7C17 4.23858 14.7614 2 12 2C9.23858 2 7 4.23858 7 7C7 9.76142 9.23858 12 12 12Z" stroke="#94a3b8" stroke-width="2" fill="none"/>
      <path d="M4 22C4 18 7.5 15 12 15C16.5 15 20 18 20 22" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/>
      <text x="12" y="46" text-anchor="middle" font-size="11" font-weight="600" fill="#94a3b8">Profil</text>
    </g>
  </g>
</svg>
'''

with open("desain_mobile_admin_pengajuan.svg", "w", encoding="utf-8") as f:
    f.write(mobile_svg)

print("Mobile SVG created successfully!")