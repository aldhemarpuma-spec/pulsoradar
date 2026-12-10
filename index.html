[PulsoRadar - Radar Híbrido de Señales sin Clickbait.html](https://github.com/user-attachments/files/36131061/PulsoRadar.-.Radar.Hibrido.de.Senales.sin.Clickbait.html)
# pulsoradar<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PulsoRadar — Radar Híbrido de Señales sin Clickbait</title>

  <!-- Google Fonts: Plus Jakarta Sans & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            canvas: '#F7F8FA',
            ink: '#0F172A',
            slateline: '#E2E8F0',
            cobalt: '#1D4ED8',
            verified: '#059669',
            critical: '#DC2626',
            noise: '#64748B'
          },
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'system-ui', '-apple-system', 'sans-serif'],
            mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace']
          }
        }
      }
    };
  </script>

  <style>
    body {
      background-color: #F7F8FA;
      color: #0F172A;
      font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
    }

    @keyframes pulseDot {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.45; transform: scale(0.85); }
    }
    .live-dot {
      animation: pulseDot 2.2s infinite ease-in-out;
    }

    /* Scrollbar sutil */
    .pr-scroll::-webkit-scrollbar { width: 5px; height: 5px; }
    .pr-scroll::-webkit-scrollbar-track { background: transparent; }
    .pr-scroll::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 9999px; }
  </style>
</head>
<body class="min-h-screen flex flex-col bg-canvas text-ink antialiased selection:bg-cobalt/15 selection:text-cobalt">

  <!-- ==================== BARRA SUPERIOR ==================== -->
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur border-b border-slateline">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
      <!-- Identidad -->
      <div class="flex items-center gap-3 min-w-0">
        <div class="w-8 h-8 rounded-lg bg-ink text-white flex items-center justify-center shrink-0">
          <svg class="w-4 h-4 text-sky-400" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M9.348 14.651a3.75 3.75 0 010-5.303m5.304 0a3.75 3.75 0 010 5.303m-7.425 2.122a6.75 6.75 0 010-9.546m9.546 0a6.75 6.75 0 010 9.546M5.106 18.894c-3.808-3.808-3.808-9.98 0-13.789m13.788 0c3.808 3.808 3.808 9.981 0 13.79M12 12h.008v.007H12V12zm.375 0a.375.375 0 11-.75 0 .375.375 0 01.75 0z" />
          </svg>
        </div>
        <div class="flex items-center gap-2.5 min-w-0">
          <span class="text-lg sm:text-xl font-extrabold tracking-tight text-ink leading-none">PulsoRadar</span>
          <span class="hidden sm:inline-flex items-center gap-1.5 px-2 py-0.5 rounded-md bg-slate-100 border border-slateline font-mono text-[10px] font-semibold text-slate-600">
            Cero clickbait
          </span>
          <span class="hidden lg:inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-emerald-50 border border-emerald-200 font-mono text-[10px] font-medium text-verified">
            <span class="w-1.5 h-1.5 rounded-full bg-verified live-dot"></span>
            Índice RSS · Actualizado 07:00
          </span>
        </div>
      </div>

      <!-- Acciones derechas: Info Costo $0 + Toggle Gratis/Pro -->
      <div class="flex items-center gap-2 sm:gap-3 shrink-0">
        <button id="btn-arch-info" type="button" class="hidden md:inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg bg-slate-50 hover:bg-slate-100 border border-slateline text-[11px] font-mono text-slate-600 transition">
          <span>Cómo funciona ($0/mes)</span>
          <svg class="w-3.5 h-3.5 text-slate-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </button>

        <!-- Selector Modo Gratis / Simular Pro -->
        <div class="inline-flex items-center p-0.5 rounded-lg bg-slate-100 border border-slateline" role="group" aria-label="Modo de plan">
          <button id="btn-plan-free" type="button" class="px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold transition">
            Modo Gratis
          </button>
          <button id="btn-plan-pro" type="button" class="px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold transition flex items-center gap-1.5">
            <span>Simular Pro</span>
            <span class="font-mono text-[9px] uppercase px-1.5 py-0.2 rounded bg-cobalt/15 text-cobalt font-bold">PRO</span>
          </button>
        </div>
      </div>
    </div>
  </header>

  <!-- ==================== MODAL ARQUITECTURA ($0/MES) ==================== -->
  <div id="arch-modal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
    <div class="w-full max-w-lg rounded-xl bg-white border border-slateline p-5 sm:p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between border-b border-slateline pb-3">
        <div class="flex items-center gap-2">
          <span class="w-2 h-2 rounded-full bg-verified"></span>
          <h3 class="text-base font-bold text-ink">Arquitectura Híbrida de Costo $0</h3>
        </div>
        <button id="btn-close-arch" type="button" class="text-slate-400 hover:text-ink p-1">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>
      <div class="text-xs sm:text-sm text-slate-600 space-y-2.5 leading-relaxed">
        <p><strong class="text-ink">1. Capa Curada (Índice RSS propio):</strong> En producción, un script gratuito en <span class="font-mono text-xs text-cobalt">GitHub Actions</span> lee 20–30 canales RSS oficiales (Steamworks, OpenAI, Godot, Stripe) 2 veces al día, puntúa cada entrada por impacto real y guarda un archivo <span class="font-mono text-xs text-verified">senales.json</span>.</p>
        <p><strong class="text-ink">2. Capa de Escape Quirúrgica:</strong> Cuando el usuario busca algo fuera del índice curado, en vez de pagar APIs comerciales de noticias ($25–$449/mes), el sistema arma búsquedas externas con operadores limpios (<span class="font-mono text-xs">site:</span>, exclusión de ruido) listas en un clic.</p>
        <p><strong class="text-ink">3. Por qué pagan los usuarios Pro:</strong> No pagan por leer noticias gratis, sino por el <em>filtro anti-rumores</em>, las alertas por palabra clave de su negocio y el resumen accionable sin relleno.</p>
      </div>
      <div class="pt-1 flex justify-end">
        <button id="btn-ok-arch" type="button" class="px-4 py-2 rounded-lg bg-ink hover:bg-slate-800 text-xs font-semibold text-white transition">Entendido</button>
      </div>
    </div>
  </div>

  <!-- ==================== CONTENIDO PRINCIPAL ==================== -->
  <main class="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6">

    <!-- ==================== CABECERA DE BÚSQUEDA + ATAJOS ==================== -->
    <section class="bg-white border border-slateline rounded-xl p-4 sm:p-5 shadow-2xs space-y-4">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <span class="font-mono text-[10px] uppercase tracking-widest text-cobalt font-semibold">Radar de Ecosistema · Tech, IA & Gaming/Dev</span>
          <h1 class="text-lg sm:text-xl font-extrabold text-ink tracking-tight">Busca señales verificadas sin tragarte rumores ni relleno</h1>
        </div>
        <div class="font-mono text-[11px] text-slate-500">
          Mostrando <span id="visible-count" class="font-bold text-ink">0</span> de <span id="total-count">0</span> señales indexadas
        </div>
      </div>

      <!-- Barra de búsqueda instantánea -->
      <div class="relative">
        <div class="pointer-events-none absolute inset-y-0 left-0 pl-3.5 flex items-center text-slate-400">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35m0 0A7.5 7.5 0 103.5 10.5a7.5 7.5 0 0013.15 6.15z" />
          </svg>
        </div>
        <input id="search-input" type="text" placeholder="Buscar en el radar curado (ej. Steam, OpenAI, Godot, comisiones, API)..." class="w-full pl-10 pr-24 py-3 rounded-lg bg-canvas border border-slateline focus:bg-white focus:border-cobalt focus:ring-2 focus:ring-cobalt/15 text-sm text-ink placeholder:text-slate-400 outline-none transition" />
        <button id="btn-clear-search" type="button" class="hidden absolute inset-y-1.5 right-2 px-2.5 rounded-md bg-white hover:bg-slate-100 border border-slateline font-mono text-[11px] font-medium text-slate-600 transition">
          Limpiar
        </button>
      </div>

      <!-- Atajos de Temas Frecuentes (Pills de 1 clic) -->
      <div class="flex flex-wrap items-center gap-1.5 pt-0.5">
        <span class="font-mono text-[10px] uppercase tracking-wider text-slate-400 mr-1">Temas frecuentes:</span>
        <button type="button" data-topic="Todos" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-ink text-white border border-ink transition">Todos</button>
        <button type="button" data-topic="Steam / Valve" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition">Steam / Valve</button>
        <button type="button" data-topic="IA & APIs" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition">IA & APIs</button>
        <button type="button" data-topic="Motores & Dev" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition">Motores & Dev</button>
        <button type="button" data-topic="Pagos & Tiendas" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition">Pagos & Tiendas</button>
        <button type="button" data-topic="Seguridad & Reglas" class="topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition">Seguridad & Reglas</button>
      </div>
    </section>

    <!-- ==================== GRID PRINCIPAL: FEED DE SEÑALES + PANEL PRO ==================== -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">

      <!-- COLUMNA IZQUIERDA (8 COLS): FILTROS DE IMPACTO + TARJETAS + SALIDA QUIRÚRGICA -->
      <section class="lg:col-span-8 space-y-4">

        <!-- Barra de filtros por nivel de impacto + Escudo Anti-Rumor (Pro) -->
        <div class="flex flex-wrap items-center justify-between gap-3 bg-white border border-slateline rounded-xl px-4 py-3">
          <div class="flex flex-wrap items-center gap-1.5">
            <button type="button" data-impact="all" class="impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-cobalt/10 text-cobalt border border-cobalt/30 transition">
              Todas las señales
            </button>
            <button type="button" data-impact="critical" class="impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-600 hover:bg-slate-100 border border-transparent transition">
              Crítico / Negocio
            </button>
            <button type="button" data-impact="official" class="impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-600 hover:bg-slate-100 border border-transparent transition">
              Actualización Oficial
            </button>
            <button type="button" data-impact="rumor" class="impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-600 hover:bg-slate-100 border border-transparent transition">
              Ruido / Rumor
            </button>
          </div>

          <!-- Escudo Anti-Rumor (Función Pro) -->
          <button id="btn-anti-rumor" type="button" class="inline-flex items-center gap-2 px-3 py-1.5 rounded-lg border text-xs font-semibold transition">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75m-3-7.036A11.959 11.959 0 013.598 6 11.99 11.99 0 003 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285z" />
            </svg>
            <span>Escudo Anti-Rumor</span>
            <span id="shield-badge" class="font-mono text-[9px] uppercase px-1.5 py-0.2 rounded bg-slate-200 text-slate-600">PRO</span>
          </button>
        </div>

        <!-- Lista de Señales Curadas -->
        <div id="signals-feed" class="space-y-3.5">
          <!-- Renderizado dinámicamente por JS -->
        </div>

        <!-- CAPA 2: VÁLVULA DE ESCAPE (BÚSQUEDA QUIRÚRGICA SIN CLICKBAIT) -->
        <div id="escape-valve-card" class="rounded-xl bg-white border border-slateline p-5 shadow-2xs space-y-4">
          <div class="flex flex-wrap items-start justify-between gap-2">
            <div class="space-y-1">
              <div class="inline-flex items-center gap-1.5 font-mono text-[10px] uppercase tracking-wider text-cobalt font-bold">
                <span>Capa 2 · Salida Quirúrgica Externa</span>
              </div>
              <h2 id="escape-title" class="text-base font-bold text-ink">
                ¿Buscas algo fuera del radar curado? Lanza una búsqueda sin clickbait
              </h2>
              <p id="escape-subtitle" class="text-xs text-slate-600 leading-relaxed">
                En lugar de abrir Google normal lleno de SEO basura, usa estos operadores pre-armados que filtran comunicados oficiales y discusión técnica real.
              </p>
            </div>
            <span id="escape-query-pill" class="font-mono text-xs px-2.5 py-1 rounded-md bg-slate-100 border border-slateline text-ink font-semibold">
              Término: "Steam"
            </span>
          </div>

          <div id="escape-buttons-grid" class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <!-- Renderizado dinámicamente según el término buscado -->
          </div>
        </div>
      </section>

      <!-- COLUMNA DERECHA (4 COLS): PANEL DE ALERTAS PERSONALIZADAS Y MONETIZACIÓN PRO -->
      <aside class="lg:col-span-4 space-y-4 lg:sticky lg:top-20">

        <!-- Tarjeta: Radar de Alertas Personalizadas -->
        <div class="bg-white border border-slateline rounded-xl p-5 shadow-2xs space-y-4">
          <div class="flex items-center justify-between border-b border-slateline pb-3">
            <div>
              <h2 class="text-sm font-extrabold text-ink">Radar de Alertas Clave</h2>
              <p class="text-[11px] text-slate-500">Resalta señales que afectan tu proyecto</p>
            </div>
            <span id="watch-limit-badge" class="font-mono text-[10px] font-semibold px-2 py-0.5 rounded bg-slate-100 border border-slateline text-slate-600">
              1/1 gratis
            </span>
          </div>

          <!-- Input para agregar palabra clave -->
          <form id="watch-form" class="flex gap-2">
            <input id="watch-input" type="text" maxlength="22" placeholder="Ej. comisión, API, Steam..." class="flex-1 min-w-0 px-3 py-2 rounded-lg bg-canvas border border-slateline focus:bg-white focus:border-cobalt text-xs text-ink outline-none transition" />
            <button type="submit" class="px-3.5 py-2 rounded-lg bg-ink hover:bg-slate-800 text-white text-xs font-semibold shrink-0 transition">
              Vigilar
            </button>
          </form>

          <!-- Tags activos -->
          <div id="watch-tags-list" class="flex flex-wrap gap-1.5">
            <!-- Renderizado por JS -->
          </div>

          <!-- Caja contextual Gratis vs Pro -->
          <div id="pro-upsell-box" class="rounded-lg bg-slate-50 border border-slateline p-3.5 space-y-2.5">
            <div class="flex items-center justify-between">
              <span class="font-mono text-[10px] uppercase tracking-wider font-bold text-cobalt">Plan Pro · $6/mes</span>
              <span class="font-mono text-[10px] text-slate-500">Simulación</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-1.5">
              <li class="flex items-center gap-1.5">
                <span class="text-verified font-bold">✓</span> Alertas ilimitadas por palabra clave
              </li>
              <li class="flex items-center gap-1.5">
                <span class="text-verified font-bold">✓</span> Escudo Anti-Rumor automático
              </li>
              <li class="flex items-center gap-1.5">
                <span class="text-verified font-bold">✓</span> Lectura de impacto práctico + Boletín Markdown
              </li>
            </ul>
            <button id="btn-sidebar-unlock" type="button" class="w-full py-2 px-3 rounded-lg bg-cobalt hover:bg-blue-800 text-white text-xs font-semibold transition">
              Activar Simulación Pro
            </button>
          </div>

          <!-- Herramienta exclusiva Pro visible cuando está activo -->
          <div id="pro-tools-box" class="hidden space-y-2.5 pt-1 border-t border-slateline">
            <div class="flex items-center justify-between">
              <span class="font-mono text-[10px] uppercase tracking-wider font-bold text-verified">Herramientas Pro Activas</span>
            </div>
            <button id="btn-export-digest" type="button" class="w-full py-2.5 px-3.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold transition flex items-center justify-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
              <span>Copiar Boletín Ejecutivo (Markdown)</span>
            </button>
          </div>
        </div>

        <!-- Tarjeta: Resumen de Fuentes RSS del Índice -->
        <div class="bg-white border border-slateline rounded-xl p-5 shadow-2xs space-y-3">
          <div class="flex items-center justify-between">
            <h3 class="font-mono text-[11px] uppercase tracking-wider font-bold text-slate-500">Fuentes Monitoreadas (RSS)</h3>
            <span class="font-mono text-[10px] text-verified font-semibold">6 activas</span>
          </div>
          <ul class="space-y-2 text-xs text-slate-600">
            <li class="flex items-center justify-between">
              <span>Steamworks Partner Blog</span>
              <span class="font-mono text-[10px] text-slate-400">Oficial</span>
            </li>
            <li class="flex items-center justify-between">
              <span>OpenAI & Gemini API Changelog</span>
              <span class="font-mono text-[10px] text-slate-400">Oficial</span>
            </li>
            <li class="flex items-center justify-between">
              <span>Godot Engine & Unity Releases</span>
              <span class="font-mono text-[10px] text-slate-400">Oficial</span>
            </li>
            <li class="flex items-center justify-between">
              <span>Stripe / Lemon Squeezy Docs</span>
              <span class="font-mono text-[10px] text-slate-400">Oficial</span>
            </li>
            <li class="flex items-center justify-between">
              <span>Agregadores & Filtraciones</span>
              <span class="font-mono text-[10px] text-amber-600">Etiquetado Ruido</span>
            </li>
          </ul>
        </div>

      </aside>
    </div>
  </main>

  <!-- ==================== PIE DE PÁGINA ==================== -->
  <footer class="border-t border-slateline bg-white py-4 px-4 text-center mt-8">
    <p class="text-xs text-slate-500">
      PulsoRadar · Prototipo de Radar Híbrido (Índice RSS Curado + Búsqueda Quirúrgica) · Arquitectura estática de costo $0.
    </p>
  </footer>

  <!-- ==================== TOAST ==================== -->
  <div id="toast-box" class="fixed bottom-5 right-5 z-50 pointer-events-none flex flex-col gap-2 max-w-sm"></div>

  <!-- ==================== LÓGICA DE PULSORADAR ==================== -->
  <script>
    (function () {
      'use strict';

      /* ------------------------------------------------------------------
       * 1. DATASET CURADO DE SEÑALES (SIMULA EL JSON GENERADO POR RSS)
       * ------------------------------------------------------------------ */
      const SIGNALS_DATA = [
        {
          id: 'sig-1',
          impact: 'critical', // 'critical' | 'official' | 'rumor'
          topic: 'Steam / Valve',
          source: 'Steamworks Partner RSS',
          time: 'Hace 2 h',
          score: 96,
          headline: 'Steam exige declarar uso de IA generativa en tiempo real y actualiza reglas de capturas en página de tienda',
          summary: 'Valve prohíbe superponer textos promocionales, puntuaciones o menciones de premios dentro de las capturas principales de la ficha. El incumplimiento oculta el juego de los listados de descubrimiento.',
          action: 'Revisa las 5 primeras capturas de tu página en Steamworks hoy y retira cualquier banner o texto superpuesto antes de la próxima revisión automática.',
          keywords: ['steam', 'valve', 'capturas', 'tienda', 'ia', 'reglas', 'steamworks']
        },
        {
          id: 'sig-2',
          impact: 'critical',
          topic: 'IA & APIs',
          source: 'OpenAI & Gemini Changelog',
          time: 'Hace 3 h',
          score: 94,
          headline: 'Reducción del 35% en costo de caché de contexto para modelos ligeros y nuevo límite por minuto en nivel 1',
          summary: 'Los endpoints de inferencia rápida aplican descuento automático en prompts repetitivos superiores a 4,096 tokens, pero endurecen el bloqueo temporal tras 3 errores 429 consecutivos.',
          action: 'Agrupa las instrucciones fijas de sistema al inicio del prompt para activar el descuento de caché e implementa espera exponencial en tus reintentos.',
          keywords: ['openai', 'gemini', 'api', 'costo', 'tokens', 'cache', 'ia', 'precio']
        },
        {
          id: 'sig-3',
          impact: 'official',
          topic: 'Motores & Dev',
          source: 'Godot Engine News RSS',
          time: 'Hace 5 h',
          score: 89,
          headline: 'Godot 4.4.1 corrige fugas de memoria en exportación WebAssembly y mejora tiempos de carga en Safari móvil',
          summary: 'El parche de mantenimiento resuelve cierres inesperados al recargar texturas comprimidas en navegadores iOS y reduce en un 18% el tamaño del binario web.',
          action: 'Si publicas prototipos web jugables desde el navegador, actualiza la plantilla de exportación para evitar caídas en iPhone.',
          keywords: ['godot', 'web', 'wasm', 'exportacion', 'safari', 'motor', 'rendimiento']
        },
        {
          id: 'sig-4',
          impact: 'critical',
          topic: 'Pagos & Tiendas',
          source: 'Stripe / Merchant Tax RSS',
          time: 'Hace 6 h',
          score: 93,
          headline: 'Nuevos umbrales de retención fiscal automática para ventas de software digital y micro-SaaS en Latinoamérica',
          summary: 'Los procesadores Merchant of Record actualizan el cálculo de IVA digital transfronterizo; las cuentas sin formulario fiscal verificado sufrirán retención preventiva del 24%.',
          action: 'Verifica en tu panel de pagos que tu perfil tributario esté aprobado antes del cierre de ciclo mensual para evitar retenciones en tus retiros.',
          keywords: ['pagos', 'stripe', 'impuestos', 'iva', 'retencion', 'comision', 'saas', 'tienda']
        },
        {
          id: 'sig-5',
          impact: 'rumor',
          topic: 'Steam / Valve',
          source: 'Foros / Agregador Gaming',
          time: 'Hace 7 h',
          score: 24,
          headline: 'Supuesta filtración afirma que Valve anunciará nueva consola doméstica junto con Half-Life 3 la próxima semana',
          summary: 'La publicación proviene de una cuenta anónima sin historial verificado y recicla cadenas de código encontradas en actualizaciones de SteamVR de hace dos años.',
          action: 'Ignorar para planificación comercial. No hay registros de certificación de hardware ni comunicados en canales oficiales de Valve.',
          keywords: ['steam', 'valve', 'half-life', 'consola', 'filtracion', 'rumor']
        },
        {
          id: 'sig-6',
          impact: 'official',
          topic: 'Steam / Valve',
          source: 'Steamworks Partner RSS',
          time: 'Hace 9 h',
          score: 87,
          headline: 'Calendario oficial de Festivales Temáticos de Steam para el primer trimestre abre registro con 6 semanas de antelación',
          summary: 'Los estudios con demo jugable verificada recibirán espacio destacado en la pestaña de próximos lanzamientos durante los 7 días del evento.',
          action: 'Inscribe tu ficha con al menos una demo funcional de 15 minutos; el tráfico orgánico de los festivales supera en 4x al de semanas normales.',
          keywords: ['steam', 'festival', 'demo', 'lanzamiento', 'trafico', 'valve']
        },
        {
          id: 'sig-7',
          impact: 'critical',
          topic: 'Seguridad & Reglas',
          source: 'GitHub Security Advisories',
          time: 'Hace 11 h',
          score: 95,
          headline: 'Vulnerabilidad crítica en paquetes populares de análisis de Markdown en cliente permite ejecución de scripts',
          summary: 'Afecta a versiones anteriores a la actualización de seguridad publicada hoy cuando se renderiza contenido externo sin sanitizar en el navegador.',
          action: 'Si renderizas texto generado por usuarios o respuestas de IA en HTML, asegúrate de escapar etiquetas o actualizar tu librería de sanitización.',
          keywords: ['seguridad', 'xss', 'markdown', 'github', 'vulnerabilidad', 'web', 'script']
        },
        {
          id: 'sig-8',
          impact: 'official',
          topic: 'Pagos & Tiendas',
          source: 'Lemon Squeezy Changelog',
          time: 'Hace 14 h',
          score: 84,
          headline: 'Soporte nativo para enlaces de pago único con licencia automática por correo sin necesidad de backend propio',
          summary: 'Permite vender herramientas estáticas o plantillas descargables entregando una clave verificable por API directamente desde el navegador.',
          action: 'Ideal para monetizar micro apps alojadas en GitHub Pages sin montar servidor ni base de datos de usuarios.',
          keywords: ['pagos', 'licencia', 'lemon squeezy', 'github pages', 'monetizar', 'saas']
        },
        {
          id: 'sig-9',
          impact: 'rumor',
          topic: 'IA & APIs',
          source: 'Redes Sociales / Hilos Virales',
          time: 'Hace 16 h',
          score: 19,
          headline: 'Hilo viral asegura que los buscadores tradicionales perderán el 90% de su tráfico antes de fin de año',
          summary: 'Cita proyecciones extrapoladas sin metodología pública ni respaldo en métricas auditadas de tráfico web global.',
          action: 'Ruido mediático. Mantén una estrategia híbrida: posicionamiento en búsquedas específicas de nicho + distribución directa.',
          keywords: ['ia', 'buscadores', 'trafico', 'seo', 'viral', 'rumor']
        },
        {
          id: 'sig-10',
          impact: 'official',
          topic: 'Motores & Dev',
          source: 'Unity Release Notes RSS',
          time: 'Hace 19 h',
          score: 82,
          headline: 'Unity 6 LTS actualiza el perfilador de memoria para compilaciones web y reduce tiempos de arranque frío en un 22%',
          summary: 'La actualización mejora la compresión Brotli en servidores estáticos y corrige advertencias de audio en Chrome y Edge.',
          action: 'Activa la descompresión de respaldo en la configuración de publicación si alojas builds en GitHub Pages.',
          keywords: ['unity', 'web', 'compilacion', 'github pages', 'motor', 'rendimiento']
        },
        {
          id: 'sig-11',
          impact: 'rumor',
          topic: 'Pagos & Tiendas',
          source: 'Foros Indie / Especulación',
          time: 'Hace 22 h',
          score: 28,
          headline: 'Rumores sobre un supuesto cambio inminente en el reparto estándar del 30% de comisión en tiendas de PC',
          summary: 'Comentarios en foros especulan con una rebaja generalizada sin ningún documento financiero ni anuncio oficial que lo respalde.',
          action: 'No bases tus proyecciones financieras en este rumor; calcula tus márgenes manteniendo el tramo estándar vigente.',
          keywords: ['comision', '30%', 'tienda', 'steam', 'margen', 'rumor']
        }
      ];

      /* ------------------------------------------------------------------
       * 2. ESTADO DE LA APLICACIÓN
       * ------------------------------------------------------------------ */
      const state = {
        isPro: false, // Inicia en Modo Gratis para mostrar monetización clara
        searchQuery: '',
        selectedTopic: 'Todos',
        impactFilter: 'all', // 'all' | 'critical' | 'official' | 'rumor'
        antiRumorShield: false, // Solo utilizable en Pro
        watchKeywords: ['steam'] // 1 gratis por defecto
      };

      /* ------------------------------------------------------------------
       * 3. REFERENCIAS AL DOM
       * ------------------------------------------------------------------ */
      const els = {
        btnPlanFree: document.getElementById('btn-plan-free'),
        btnPlanPro: document.getElementById('btn-plan-pro'),
        btnArchInfo: document.getElementById('btn-arch-info'),
        archModal: document.getElementById('arch-modal'),
        btnCloseArch: document.getElementById('btn-close-arch'),
        btnOkArch: document.getElementById('btn-ok-arch'),

        searchInput: document.getElementById('search-input'),
        btnClearSearch: document.getElementById('btn-clear-search'),
        topicPills: document.querySelectorAll('.topic-pill'),
        impactTabs: document.querySelectorAll('.impact-tab'),
        btnAntiRumor: document.getElementById('btn-anti-rumor'),
        shieldBadge: document.getElementById('shield-badge'),

        visibleCount: document.getElementById('visible-count'),
        totalCount: document.getElementById('total-count'),
        signalsFeed: document.getElementById('signals-feed'),

        // Escape valve
        escapeValveCard: document.getElementById('escape-valve-card'),
        escapeTitle: document.getElementById('escape-title'),
        escapeSubtitle: document.getElementById('escape-subtitle'),
        escapeQueryPill: document.getElementById('escape-query-pill'),
        escapeButtonsGrid: document.getElementById('escape-buttons-grid'),

        // Watchlist & Pro sidebar
        watchLimitBadge: document.getElementById('watch-limit-badge'),
        watchForm: document.getElementById('watch-form'),
        watchInput: document.getElementById('watch-input'),
        watchTagsList: document.getElementById('watch-tags-list'),
        proUpsellBox: document.getElementById('pro-upsell-box'),
        btnSidebarUnlock: document.getElementById('btn-sidebar-unlock'),
        proToolsBox: document.getElementById('pro-tools-box'),
        btnExportDigest: document.getElementById('btn-export-digest'),

        toastBox: document.getElementById('toast-box')
      };

      /* ------------------------------------------------------------------
       * 4. UTILIDADES
       * ------------------------------------------------------------------ */
      function showToast(message, type = 'info') {
        const styles = {
          info: 'bg-ink text-white border-ink',
          success: 'bg-verified text-white border-verified',
          warn: 'bg-cobalt text-white border-cobalt'
        };
        const el = document.createElement('div');
        el.className = `pointer-events-auto px-4 py-3 rounded-xl border shadow-lg text-xs font-medium transition-all duration-300 translate-y-2 opacity-0 ${styles[type] || styles.info}`;
        el.textContent = message;
        els.toastBox.appendChild(el);
        requestAnimationFrame(() => el.classList.remove('translate-y-2', 'opacity-0'));
        setTimeout(() => {
          el.classList.add('translate-y-2', 'opacity-0');
          setTimeout(() => el.remove(), 300);
        }, 3000);
      }

      function normalizeText(str) {
        return (str || '')
          .toLowerCase()
          .normalize('NFD')
          .replace(/[\u0300-\u036f]/g, '');
      }

      function matchesWatchKeywords(signal) {
        if (state.watchKeywords.length === 0) return [];
        const haystack = normalizeText(
          `${signal.headline} ${signal.summary} ${signal.topic} ${signal.keywords.join(' ')}`
        );
        return state.watchKeywords.filter((kw) => haystack.includes(normalizeText(kw)));
      }

      /* ------------------------------------------------------------------
       * 5. FILTRADO DEL ÍNDICE CURADO
       * ------------------------------------------------------------------ */
      function getFilteredSignals() {
        const q = normalizeText(state.searchQuery.trim());

        return SIGNALS_DATA.filter((sig) => {
          // 1. Escudo anti-rumor (Pro)
          if (state.isPro && state.antiRumorShield && sig.impact === 'rumor') {
            return false;
          }

          // 2. Filtro por tema frecuente
          if (state.selectedTopic !== 'Todos' && sig.topic !== state.selectedTopic) {
            return false;
          }

          // 3. Filtro por nivel de impacto
          if (state.impactFilter !== 'all' && sig.impact !== state.impactFilter) {
            return false;
          }

          // 4. Búsqueda por texto
          if (q) {
            const searchable = normalizeText(
              `${sig.headline} ${sig.summary} ${sig.source} ${sig.topic} ${sig.keywords.join(' ')}`
            );
            return searchable.includes(q);
          }

          return true;
        });
      }

      /* ------------------------------------------------------------------
       * 6. RENDERIZADO DE INTERFAZ
       * ------------------------------------------------------------------ */
      function renderPlanState() {
        if (state.isPro) {
          els.btnPlanPro.className = 'px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold bg-white text-ink shadow-2xs transition flex items-center gap-1.5';
          els.btnPlanFree.className = 'px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold text-slate-600 hover:text-ink transition';
          els.proUpsellBox.classList.add('hidden');
          els.proToolsBox.classList.remove('hidden');
          els.watchLimitBadge.textContent = `${state.watchKeywords.length} activas (Pro)`;
          els.watchLimitBadge.className = 'font-mono text-[10px] font-semibold px-2 py-0.5 rounded bg-emerald-50 border border-emerald-200 text-verified';
        } else {
          state.antiRumorShield = false;
          els.btnPlanFree.className = 'px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold bg-white text-ink shadow-2xs transition';
          els.btnPlanPro.className = 'px-2.5 sm:px-3 py-1.5 rounded-md text-[11px] sm:text-xs font-semibold text-slate-600 hover:text-ink transition flex items-center gap-1.5';
          els.proUpsellBox.classList.remove('hidden');
          els.proToolsBox.classList.add('hidden');
          els.watchLimitBadge.textContent = `${state.watchKeywords.length}/1 gratis`;
          els.watchLimitBadge.className = 'font-mono text-[10px] font-semibold px-2 py-0.5 rounded bg-slate-100 border border-slateline text-slate-600';
        }

        // Estado visual del Escudo Anti-Rumor
        if (state.isPro && state.antiRumorShield) {
          els.btnAntiRumor.className = 'inline-flex items-center gap-2 px-3 py-1.5 rounded-lg border border-verified bg-emerald-50 text-verified text-xs font-semibold transition';
          els.shieldBadge.textContent = 'ACTIVO';
          els.shieldBadge.className = 'font-mono text-[9px] uppercase px-1.5 py-0.2 rounded bg-verified text-white font-bold';
        } else {
          els.btnAntiRumor.className = 'inline-flex items-center gap-2 px-3 py-1.5 rounded-lg border border-slateline bg-slate-50 hover:bg-slate-100 text-slate-700 text-xs font-semibold transition';
          els.shieldBadge.textContent = state.isPro ? 'OFF' : 'PRO';
          els.shieldBadge.className = 'font-mono text-[9px] uppercase px-1.5 py-0.2 rounded bg-slate-200 text-slate-600 font-bold';
        }
      }

      function renderWatchKeywords() {
        els.watchTagsList.innerHTML = '';
        if (state.watchKeywords.length === 0) {
          els.watchTagsList.innerHTML = '<span class="text-[11px] text-slate-400">Sin palabras clave vigiladas.</span>';
          return;
        }

        state.watchKeywords.forEach((kw) => {
          const tag = document.createElement('span');
          tag.className = 'inline-flex items-center gap-1.5 px-2.5 py-1 rounded-md bg-cobalt/10 border border-cobalt/25 text-cobalt font-mono text-xs font-semibold';
          tag.innerHTML = `
            <span>#${kw}</span>
            <button type="button" aria-label="Quitar ${kw}" class="hover:text-ink leading-none">&times;</button>
          `;
          tag.querySelector('button').addEventListener('click', () => {
            state.watchKeywords = state.watchKeywords.filter((item) => item !== kw);
            renderPlanState();
            renderWatchKeywords();
            renderSignalsFeed();
          });
          els.watchTagsList.appendChild(tag);
        });
      }

      function getImpactMeta(impact) {
        if (impact === 'critical') {
          return {
            label: 'CRÍTICO · NEGOCIO',
            badgeClass: 'bg-red-50 text-critical border-red-200',
            borderAccent: 'border-l-4 border-l-critical'
          };
        }
        if (impact === 'official') {
          return {
            label: 'ACTUALIZACIÓN OFICIAL',
            badgeClass: 'bg-emerald-50 text-verified border-emerald-200',
            borderAccent: 'border-l-4 border-l-verified'
          };
        }
        return {
          label: 'RUIDO / RUMOR',
          badgeClass: 'bg-slate-100 text-noise border-slate-200',
          borderAccent: 'border-l-4 border-l-slate-300 opacity-85'
        };
      }

      function renderSignalsFeed() {
        const filtered = getFilteredSignals();
        els.totalCount.textContent = SIGNALS_DATA.length;
        els.visibleCount.textContent = filtered.length;
        els.signalsFeed.innerHTML = '';

        if (filtered.length === 0) {
          const qDisplay = state.searchQuery.trim() || state.selectedTopic;
          const empty = document.createElement('div');
          empty.className = 'rounded-xl bg-white border border-dashed border-slate-300 p-6 text-center space-y-2';
          empty.innerHTML = `
            <p class="text-sm font-bold text-ink">No hay señales curadas para "${qDisplay}" en el corte de hoy</p>
            <p class="text-xs text-slate-500 max-w-md mx-auto">
              El índice curado solo incluye eventos verificados de las últimas 24 horas. Usa la <strong>Salida Quirúrgica</strong> justo debajo para rastrear este término sin clickbait.
            </p>
          `;
          els.signalsFeed.appendChild(empty);
        } else {
          filtered.forEach((sig) => {
            const meta = getImpactMeta(sig.impact);
            const matchedWatches = matchesWatchKeywords(sig);
            const card = document.createElement('article');
            card.className = `rounded-xl bg-white border border-slateline ${meta.borderAccent} p-4 sm:p-5 shadow-2xs space-y-3 transition hover:border-slate-300`;

            const watchBadgesHtml = matchedWatches.length > 0
              ? matchedWatches.map((w) => `<span class="font-mono text-[10px] px-2 py-0.5 rounded bg-amber-100 text-amber-900 border border-amber-300 font-bold">ALERTA #${w.toUpperCase()}</span>`).join(' ')
              : '';

            const proActionBlock = state.isPro
              ? `
                <div class="rounded-lg bg-slate-50 border border-slateline p-3 space-y-1">
                  <div class="flex items-center justify-between">
                    <span class="font-mono text-[10px] uppercase tracking-wider font-bold text-cobalt">Impacto Práctico · Qué hacer</span>
                    <span class="font-mono text-[10px] text-verified font-semibold">Desbloqueado Pro</span>
                  </div>
                  <p class="text-xs text-slate-700 leading-relaxed">${sig.action}</p>
                </div>
              `
              : `
                <div class="rounded-lg bg-slate-50 border border-slateline p-3 flex flex-wrap items-center justify-between gap-2">
                  <div class="flex items-center gap-2 min-w-0">
                    <svg class="w-4 h-4 text-slate-400 shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 10.5V6.75a4.5 4.5 0 10-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 002.25-2.25v-6.75a2.25 2.25 0 00-2.25-2.25H6.75a2.25 2.25 0 00-2.25 2.25v6.75a2.25 2.25 0 002.25 2.25z" />
                    </svg>
                    <span class="text-xs text-slate-500 truncate">Lectura de impacto práctico y acción recomendada oculta</span>
                  </div>
                  <button type="button" class="unlock-inline-btn font-mono text-[11px] font-semibold text-cobalt hover:underline shrink-0">
                    Ver en Pro →
                  </button>
                </div>
              `;

            card.innerHTML = `
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex flex-wrap items-center gap-1.5">
                  <span class="font-mono text-[10px] font-bold px-2 py-0.5 rounded border ${meta.badgeClass}">${meta.label}</span>
                  <span class="font-mono text-[10px] px-2 py-0.5 rounded bg-slate-100 text-slate-600">${sig.topic}</span>
                  ${watchBadgesHtml}
                </div>
                <div class="flex items-center gap-2 font-mono text-[11px] text-slate-500">
                  <span>${sig.source}</span>
                  <span>·</span>
                  <span>${sig.time}</span>
                  <span class="px-1.5 py-0.5 rounded bg-slate-100 text-ink font-bold" title="Puntuación de señal verificada">Señal ${sig.score}/100</span>
                </div>
              </div>

              <div class="space-y-1.5">
                <h3 class="text-base sm:text-[17px] font-bold text-ink leading-snug">${sig.headline}</h3>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">${sig.summary}</p>
              </div>

              ${proActionBlock}
            `;

            const inlineBtn = card.querySelector('.unlock-inline-btn');
            if (inlineBtn) {
              inlineBtn.addEventListener('click', () => {
                state.isPro = true;
                renderPlanState();
                renderSignalsFeed();
                showToast('Vista previa Pro activada: lecturas de impacto desbloqueadas.', 'success');
              });
            }

            els.signalsFeed.appendChild(card);
          });
        }

        renderEscapeValve(filtered.length);
      }

      /* ------------------------------------------------------------------
       * 7. CAPA 2: VÁLVULA DE ESCAPE QUIRÚRGICA
       * ------------------------------------------------------------------ */
      function renderEscapeValve(matchCount) {
        const rawTerm = state.searchQuery.trim() || (state.selectedTopic !== 'Todos' ? state.selectedTopic : 'Steam');
        els.escapeQueryPill.textContent = `Término: "${rawTerm}"`;

        if (matchCount === 0) {
          els.escapeValveCard.className = 'rounded-xl bg-blue-50/70 border-2 border-cobalt/40 p-5 shadow-sm space-y-4';
          els.escapeTitle.textContent = `Sin coincidencias en el índice RSS: activa la Salida Quirúrgica para "${rawTerm}"`;
        } else {
          els.escapeValveCard.className = 'rounded-xl bg-white border border-slateline p-5 shadow-2xs space-y-4';
          els.escapeTitle.textContent = '¿Necesitas rastrear más allá del índice RSS? Salida quirúrgica sin clickbait';
        }

        const encoded = encodeURIComponent(rawTerm);
        const officialQuery = encodeURIComponent(`"${rawTerm}" (changelog OR announcement OR "release notes" OR blog) -rumor -leak`);
        const techForumQuery = encodeURIComponent(`"${rawTerm}" (site:reddit.com OR site:news.ycombinator.com)`);
        const docsQuery = encodeURIComponent(`"${rawTerm}" (docs OR documentation OR API OR policy)`);

        const options = [
          {
            title: '1. Solo anuncios y changelogs',
            desc: 'Excluye rumores y filtraciones; prioriza notas oficiales.',
            operator: `("${rawTerm}" changelog OR announcement) -rumor -leak`,
            url: `https://www.google.com/search?q=${officialQuery}`
          },
          {
            title: '2. Discusión técnica real',
            desc: 'Filtra únicamente hilos de Reddit y Hacker News.',
            operator: `"${rawTerm}" site:reddit.com OR site:news.ycombinator.com`,
            url: `https://www.google.com/search?q=${techForumQuery}`
          },
          {
            title: '3. Documentación y políticas',
            desc: 'Va directo a reglas, precios de API y documentación.',
            operator: `"${rawTerm}" (docs OR API OR policy)`,
            url: `https://duckduckgo.com/?q=${docsQuery}`
          }
        ];

        els.escapeButtonsGrid.innerHTML = options.map((opt) => `
          <a href="${opt.url}" target="_blank" rel="noopener noreferrer" class="group rounded-lg bg-white hover:bg-slate-50 border border-slateline hover:border-cobalt p-3.5 flex flex-col justify-between gap-2.5 transition">
            <div class="space-y-1">
              <div class="flex items-center justify-between gap-1">
                <span class="text-xs font-bold text-ink group-hover:text-cobalt transition">${opt.title}</span>
                <svg class="w-3.5 h-3.5 text-slate-400 group-hover:text-cobalt shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 6H5.25A2.25 2.25 0 003 8.25v10.5A2.25 2.25 0 005.25 21h10.5A2.25 2.25 0 0018 18.75V10.5m-10.5 6L21 3m0 0h-5.25M21 3v5.25" />
                </svg>
              </div>
              <p class="text-[11px] text-slate-500 leading-snug">${opt.desc}</p>
            </div>
            <code class="block px-2 py-1 rounded bg-canvas border border-slateline font-mono text-[10px] text-slate-600 truncate" title="${opt.operator}">
              ${opt.operator}
            </code>
          </a>
        `).join('');
      }

      /* ------------------------------------------------------------------
       * 8. EXPORTAR BOLETÍN EJECUTIVO EN MARKDOWN (PRO)
       * ------------------------------------------------------------------ */
      function exportMarkdownDigest() {
        const filtered = getFilteredSignals().filter((s) => s.impact !== 'rumor');
        const lines = [
          `# PulsoRadar · Boletín Ejecutivo de Señales`,
          `Tema: ${state.selectedTopic} | Señales verificadas: ${filtered.length}`,
          ``
        ];

        filtered.forEach((s) => {
          lines.push(`### [${s.impact === 'critical' ? 'CRÍTICO' : 'OFICIAL'}] ${s.headline}`);
          lines.push(`- **Fuente:** ${s.source} (${s.time}) · Señal ${s.score}/100`);
          lines.push(`- **Resumen:** ${s.summary}`);
          lines.push(`- **Acción recomendada:** ${s.action}`);
          lines.push(``);
        });

        const text = lines.join('\n');
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try {
          document.execCommand('copy');
          showToast('Boletín ejecutivo copiado al portapapeles en formato Markdown.', 'success');
        } catch (_) {
          showToast('No se pudo copiar el boletín.', 'info');
        }
        ta.remove();
      }

      /* ------------------------------------------------------------------
       * 9. EVENT LISTENERS
       * ------------------------------------------------------------------ */
      els.btnPlanFree.addEventListener('click', () => {
        state.isPro = false;
        renderPlanState();
        renderSignalsFeed();
      });

      els.btnPlanPro.addEventListener('click', () => {
        state.isPro = true;
        renderPlanState();
        renderSignalsFeed();
      });

      els.btnSidebarUnlock.addEventListener('click', () => {
        state.isPro = true;
        renderPlanState();
        renderSignalsFeed();
        showToast('Simulación Pro activada.', 'success');
      });

      // Modal Arquitectura
      const toggleArchModal = (show) => els.archModal.classList.toggle('hidden', !show);
      els.btnArchInfo.addEventListener('click', () => toggleArchModal(true));
      els.btnCloseArch.addEventListener('click', () => toggleArchModal(false));
      els.btnOkArch.addEventListener('click', () => toggleArchModal(false));
      els.archModal.addEventListener('click', (e) => {
        if (e.target === els.archModal) toggleArchModal(false);
      });

      // Buscador instantáneo
      els.searchInput.addEventListener('input', (e) => {
        state.searchQuery = e.target.value;
        els.btnClearSearch.classList.toggle('hidden', state.searchQuery.trim().length === 0);
        renderSignalsFeed();
      });

      els.btnClearSearch.addEventListener('click', () => {
        state.searchQuery = '';
        els.searchInput.value = '';
        els.btnClearSearch.classList.add('hidden');
        renderSignalsFeed();
      });

      // Atajos de temas frecuentes
      els.topicPills.forEach((pill) => {
        pill.addEventListener('click', () => {
          state.selectedTopic = pill.dataset.topic;
          els.topicPills.forEach((p) => {
            const active = p.dataset.topic === state.selectedTopic;
            p.className = active
              ? 'topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-ink text-white border border-ink transition'
              : 'topic-pill px-3 py-1.5 rounded-lg text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slateline transition';
          });
          renderSignalsFeed();
        });
      });

      // Tabs de impacto
      els.impactTabs.forEach((tab) => {
        tab.addEventListener('click', () => {
          state.impactFilter = tab.dataset.impact;
          els.impactTabs.forEach((t) => {
            const active = t.dataset.impact === state.impactFilter;
            t.className = active
              ? 'impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-cobalt/10 text-cobalt border border-cobalt/30 transition'
              : 'impact-tab px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-600 hover:bg-slate-100 border border-transparent transition';
          });
          renderSignalsFeed();
        });
      });

      // Escudo Anti-Rumor
      els.btnAntiRumor.addEventListener('click', () => {
        if (!state.isPro) {
          showToast('El Escudo Anti-Rumor es una función Pro. Activa "Simular Pro" arriba para probarlo.', 'warn');
          return;
        }
        state.antiRumorShield = !state.antiRumorShield;
        renderPlanState();
        renderSignalsFeed();
      });

      // Watchlist de palabras clave
      els.watchForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const raw = els.watchInput.value.trim().toLowerCase();
        if (!raw) return;

        if (state.watchKeywords.includes(raw)) {
          showToast(`Ya estás vigilando "${raw}".`, 'info');
          els.watchInput.value = '';
          return;
        }

        if (!state.isPro && state.watchKeywords.length >= 1) {
          showToast('El plan gratis permite 1 palabra clave. Activa "Simular Pro" para agregar ilimitadas.', 'warn');
          return;
        }

        state.watchKeywords.push(raw);
        els.watchInput.value = '';
        renderPlanState();
        renderWatchKeywords();
        renderSignalsFeed();
        showToast(`Alerta activada para #${raw}.`, 'success');
      });

      els.btnExportDigest.addEventListener('click', exportMarkdownDigest);

      /* ------------------------------------------------------------------
       * 10. INICIALIZACIÓN
       * ------------------------------------------------------------------ */
      renderPlanState();
      renderWatchKeywords();
      renderSignalsFeed();
    })();
  </script>
</body>
</html>
