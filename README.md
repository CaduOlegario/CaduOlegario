<div align="center">

<img src="./assets/header.svg" width="100%" alt="Cadu Olegário, Front-end Engineer" />

**Front-end Engineer** com mais de 6 anos em **React, Next.js e TypeScript**.<br/>
Construo a interface de produtos web de ponta a ponta, do Figma ao deploy, e crio as **ferramentas** que faltam no caminho.<br/>
Já entreguei produto de assinatura digital, plataforma de conteúdo com IA e portais de viagem. Aberto a vagas remotas.

<a href="https://www.linkedin.com/in/caduolegario/"><img src="https://img.shields.io/badge/LinkedIn-44475a?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iIzhiZTlmZCIgZmlsbC1ydWxlPSJldmVub2RkIiBkPSJNNCAxaDE2YTMgMyAwIDAgMSAzIDN2MTZhMyAzIDAgMCAxLTMgM0g0YTMgMyAwIDAgMS0zLTNWNGEzIDMgMCAwIDEgMy0zek02LjYgNC45YTEuOSAxLjkgMCAxIDAgMCAzLjggMS45IDEuOSAwIDAgMCAwLTMuOHpNNSAxMGgzLjJ2OUg1ek0xMC4yIDEwaDN2MS4zYy41LS45IDEuNi0xLjYgMy4xLTEuNiAzIDAgMy43IDIgMy43IDQuNVYxOWgtMy4ydi00LjRjMC0xLjEtLjEtMi4zLTEuNS0yLjNzLTEuNyAxLjEtMS43IDIuM1YxOWgtMy40eiIvPjwvc3ZnPg%3D%3D" alt="LinkedIn" /></a>
<a href="mailto:cadusilva.sacra@gmail.com"><img src="https://img.shields.io/badge/Email-44475a?style=flat-square&logo=gmail&logoColor=ff5555" alt="Email" /></a>
<a href="https://cadu-olegario-space.vercel.app"><img src="https://img.shields.io/badge/Portfólio-44475a?style=flat-square&logo=vercel&logoColor=f8f8f2" alt="Portfólio" /></a>
<img src="https://komarev.com/ghpvc/?username=CaduOlegario&style=flat-square&color=6272a4&label=visitas" alt="Visitas ao perfil" />

</div>

<br />

<table>
<tr>
<td width="33%" valign="top">

#### 🧩 Front-end de produto
React, Next.js (App Router) e TypeScript em produção: migração de Gatsby para Next.js 15, performance e SEO, formulários com React Hook Form e Zod, dados com React Query e testes com Jest, Testing Library e Playwright.

</td>
<td width="33%" valign="top">

#### 🤖 Agentes de IA
Claude Code, Codex e Gemini no dia a dia: tool use, MCP, orquestração multiagente, hooks como guardrails e um modelo revisando o outro (LLM-as-a-judge). Em produto: OpenAI com streaming e roteamento entre provedores.

</td>
<td width="33%" valign="top">

#### ⚙️ Ferramentas próprias
Extensão de Chrome para pixel perfect, estúdio de vídeo por código e scripts em Python e Node que automatizam o trabalho repetitivo. Quando a ferramenta não existe, eu construo.

</td>
</tr>
</table>

### `$ cat ./principal-projeto`

## 📐 Figma Layout Inspector

**Extensão de Chrome para construir páginas pixel perfect.** Você coloca o design do Figma por cima da página em desenvolvimento, vê onde ela diverge, descobre o motivo provável, corrige e compara de novo, sem sair do navegador.

Conferir layout no olho deixa passar 2 px de espaçamento, um peso de fonte trocado ou uma quebra em um breakpoint. A extensão troca o "acho que está igual" por uma diferença medida.

<table>
<tr>
<th width="170" align="left">Etapa</th>
<th width="676" align="left">O que a ferramenta faz</th>
</tr>
<tr>
<td width="170" valign="top">🖼️&nbsp;<b>Sobrepor</b></td>
<td width="676" valign="top">Referência em PNG, JPG ou WebP com opacidade, onion skin, difference e slider, alinhada por duas âncoras ou ajustada a um elemento</td>
</tr>
<tr>
<td width="170" valign="top">🔥&nbsp;<b>Comparar</b></td>
<td width="676" valign="top">Pixel diff com heatmap e regiões divergentes, ligadas aos elementos do DOM que provavelmente as causam</td>
</tr>
<tr>
<td width="170" valign="top">🔍&nbsp;<b>Investigar</b></td>
<td width="676" valign="top">Box model, Flexbox, Grid, tipografia, transforms e stacking context do elemento</td>
</tr>
<tr>
<td width="170" valign="top">🩺&nbsp;<b>Corrigir</b></td>
<td width="676" valign="top">Auditoria com severidade, causa provável e ação sugerida, com preview de CSS e undo</td>
</tr>
<tr>
<td width="170" valign="top">📈&nbsp;<b>Acompanhar</b></td>
<td width="676" valign="top">Baseline por página e breakpoint, histórico, melhor resultado e aprovação</td>
</tr>
<tr>
<td width="170" valign="top">📤&nbsp;<b>Entregar</b></td>
<td width="676" valign="top">Relatório em JSON, CSV, Markdown, HTML ou PNG anotado</td>
</tr>
</table>

Funciona em sites, SPAs, localhost, arquivos locais e HTML de e-mail. **Tudo fica no navegador:** sem backend, sem telemetria e sem upload.

`Manifest V3` `Side Panel API` `Shadow DOM` `IndexedDB` `Pixelmatch` `183 testes unitários em Node`

### `$ ls ./projetos`

<table>
<tr>
<th width="190" align="left">Projeto</th>
<th width="500" align="left">O que faz</th>
<th width="156" align="left">Stack</th>
</tr>
<tr>
<td width="190" valign="top">🎬&nbsp;<b>Motion&nbsp;Studio</b></td>
<td width="500" valign="top">Transforma um tema em vídeo vertical curto com narração, legenda e capa. Um assistente de IA conduz o pipeline, a pessoa aprova o roteiro, e portões automáticos barram vídeo com erro de layout, áudio fora do padrão ou render que muda entre duas execuções.</td>
<td width="156" valign="top"><code>JavaScript</code><br /><code>GSAP</code><br /><code>three.js</code><br /><code>Python</code></td>
</tr>
<tr>
<td width="190" valign="top">🎸&nbsp;<b>Guitar&nbsp;Music&nbsp;Tutor</b></td>
<td width="500" valign="top">Braço de guitarra interativo com escalas, arpejos e acordes nos 12 tons, digitação, identificador de acordes e folhas em PDF para aula. Instala como PWA e funciona offline.</td>
<td width="156" valign="top"><code>Django</code><br /><code>JavaScript</code><br /><code>PostgreSQL</code></td>
</tr>
<tr>
<td width="190" valign="top">🧬&nbsp;<b>PersonaFlow</b></td>
<td width="500" valign="top">Cria personagens virtuais com "DNA visual" fixo e gera prompts consistentes para Midjourney, FLUX e Stable Diffusion, com login, cotas e escolha do provedor de IA.</td>
<td width="156" valign="top"><code>Next.js&nbsp;16</code><br /><code>Prisma</code><br /><code>Better-Auth</code></td>
</tr>
<tr>
<td width="190" valign="top">🎼&nbsp;<b>AI&nbsp;Composer</b></td>
<td width="500" valign="top">Gera prompts musicais para o Suno. Sobe com um comando: aplicação, banco, cache, armazenamento e captura de e-mail em containers.</td>
<td width="156" valign="top"><code>Next.js&nbsp;16</code><br /><code>PostgreSQL</code><br /><code>Redis</code><br /><code>Docker</code></td>
</tr>
<tr>
<td width="190" valign="top">📊&nbsp;<b>AI&nbsp;Music<br />Niche&nbsp;Finder</b></td>
<td width="500" valign="top">Pesquisa nichos de canais de música com dados reais do YouTube, analisa concorrentes e vídeos e só monta o plano depois de coletar evidência.</td>
<td width="156" valign="top"><code>React</code><br /><code>Express</code><br /><code>Python</code></td>
</tr>
<tr>
<td width="190" valign="top">🖥️&nbsp;<a href="https://cadu-olegario-space.vercel.app"><b>Portfólio</b></a></td>
<td width="500" valign="top">Desktop no estilo macOS, com área protegida para visitar projetos privados e painel com login do GitHub para escolher o que aparece.</td>
<td width="156" valign="top"><code>Next.js&nbsp;15</code><br /><code>Auth.js</code><br /><code>Turso</code><br /><code>Drizzle</code></td>
</tr>
</table>

<sub>O código desses projetos é privado. Mostro numa conversa.</sub>

### `$ git log --experience`

<table>
<tr>
<th width="130" align="left">Quando</th>
<th width="150" align="left">Onde</th>
<th width="566" align="left">O que entreguei</th>
</tr>
<tr>
<td width="130" valign="top">2026&nbsp;→&nbsp;hoje</td>
<td width="150" valign="top"><b>Tiki</b></td>
<td width="566" valign="top">Migração de um portal imobiliário de alto tráfego de Gatsby para Next.js 15, com filtros dinâmicos e sitemap refeitos, além de sites e landing pages para vários clientes</td>
</tr>
<tr>
<td width="130" valign="top">2023&nbsp;→&nbsp;2026</td>
<td width="150" valign="top"><b>Signater</b></td>
<td width="566" valign="top">Liderança do front-end de um produto de gestão de documentos e assinaturas digitais, desde a concepção, com testes unitários e de ponta a ponta</td>
</tr>
<tr>
<td width="130" valign="top">2022&nbsp;→&nbsp;2023</td>
<td width="150" valign="top"><b>Infinity&nbsp;Copy</b></td>
<td width="566" valign="top">Plataforma de conteúdo e marketing com IA: integração com OpenAI, respostas em streaming, tempo real e editor de texto</td>
</tr>
<tr>
<td width="130" valign="top">2021&nbsp;→&nbsp;2023</td>
<td width="150" valign="top"><b>Viajar&nbsp;Faz&nbsp;Bem</b></td>
<td width="566" valign="top">Reserva de viagens, compra de pontos, portal interno e portal de hotéis parceiros</td>
</tr>
<tr>
<td width="130" valign="top">2021</td>
<td width="150" valign="top"><b>Infinity&nbsp;Base</b></td>
<td width="566" valign="top">Plataforma para traders, com gráficos e comunidade, do zero à entrega</td>
</tr>
<tr>
<td width="130" valign="top">2020&nbsp;→&nbsp;2021</td>
<td width="150" valign="top"><b>Bytebio</b></td>
<td width="566" valign="top">Aplicações React, sites, landing pages e APIs em Node.js e PHP</td>
</tr>
</table>

### `$ stack`

<p>
  <img src="https://skillicons.dev/icons?i=ts,js,html,css,python,php&theme=dark" alt="TypeScript, JavaScript, HTML, CSS, Python, PHP" /><br/>
  <img src="https://skillicons.dev/icons?i=react,nextjs,redux,tailwind,sass,styledcomponents,nodejs,threejs&theme=dark" alt="React, Next.js, Redux, Tailwind, Sass, Styled Components, Node.js, three.js" /><br/>
  <img src="https://skillicons.dev/icons?i=django,postgres,prisma,mysql,redis,docker,vercel,wordpress&theme=dark" alt="Django, PostgreSQL, Prisma, MySQL, Redis, Docker, Vercel, WordPress" /><br/>
  <img src="https://skillicons.dev/icons?i=git,github,jest,vite,figma,gulp&theme=dark" alt="Git, GitHub, Jest, Vite, Figma, Gulp" />
</p>

<p>
  <img src="https://img.shields.io/badge/OpenAI_API-44475a?style=flat-square" alt="OpenAI API" />
  <img src="https://img.shields.io/badge/Claude_Code-44475a?style=flat-square&logo=claude&logoColor=bd93f9" alt="Claude Code" />
  <img src="https://img.shields.io/badge/MCP-44475a?style=flat-square&logo=modelcontextprotocol&logoColor=bd93f9" alt="MCP" />
  <img src="https://img.shields.io/badge/Gemini_API-44475a?style=flat-square&logo=googlegemini&logoColor=8be9fd" alt="Gemini API" />
  <img src="https://img.shields.io/badge/Playwright-44475a?style=flat-square" alt="Playwright" />
  <img src="https://img.shields.io/badge/Testing_Library-44475a?style=flat-square&logo=testinglibrary&logoColor=ff5555" alt="Testing Library" />
  <img src="https://img.shields.io/badge/React_Query-44475a?style=flat-square&logo=reactquery&logoColor=ff5555" alt="React Query" />
  <img src="https://img.shields.io/badge/Zod-44475a?style=flat-square&logo=zod&logoColor=8be9fd" alt="Zod" />
  <img src="https://img.shields.io/badge/shadcn/ui-44475a?style=flat-square&logo=shadcnui&logoColor=f8f8f2" alt="shadcn/ui" />
  <img src="https://img.shields.io/badge/Chrome_Extensions_MV3-44475a?style=flat-square&logo=googlechrome&logoColor=ffb86c" alt="Chrome Extensions MV3" />
</p>

### `$ git log --stats`

<div align="center">

<img src="./assets/contributions.svg" width="100%" alt="Gráfico de contribuições, com as privadas incluídas" />

<br /><br />

<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=CaduOlegario&theme=dracula&hide_border=true&bg_color=282a36&title_color=ff79c6&disable_animations=true&layout=compact&custom_title=Linguagens%20mais%20usadas&hide=html,css,blade,java,ejs,php,shell,vue,objective-c,ruby,starlark,swift,c" alt="Linguagens mais usadas" />

</div>

<details>
<summary><b>English</b></summary>

Front-end engineer with 6+ years building web products with React, Next.js and TypeScript. I migrated a high-traffic real estate portal from Gatsby to Next.js 15, led the front-end of a digital signature product and worked on an AI content platform integrated with OpenAI. I also build my own tools, such as a Chrome extension that overlays Figma designs on a live page to build pixel-perfect layouts. Open to remote roles.

</details>
