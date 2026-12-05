---
name: creative-motion-engineering
description: Engenharia de animações de alto impacto, micro-interações táteis e storytelling cinético usando Anime.js (v4 / v3), SVG morphing, Scroll Observer e física de molas (springs) para interfaces e narrativas visuais.
---

# 🪄 Skill: Creative Motion Engineering & Anime.js Mastery (v4.0.0)

Esta skill estabelece os princípios de arquitetura cinética, física de interfaces e micro-interações interativas utilizando o motor **Anime.js** (com foco na arquitetura moderna **v4.0.0** e suporte a **v3.2**).

## Escolha o papel do movimento

Para feedback de uma ação, mantenha a transição breve e preserve a resposta ao teclado. Em narrativas visuais, use movimento para explicar uma relação ou sequência. Escolha duração e efeitos pelo conteúdo, pelas condições de uso e pelos tokens de movimento do projeto. Respeite a preferência de movimento reduzido.

## Exemplos de implementação

### A. Contadores numéricos
Para apresentar uma métrica sem atrasar a atualização do conteúdo:

```javascript
// Exemplo com a API anime() do Anime.js v3
function animarContador(elementoId, valorFinal, locale, duracao = 350) {
  const el = document.getElementById(elementoId);
  if (!el) return;
  
  const formatador = new Intl.NumberFormat(locale, { maximumFractionDigits: 0 });
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    el.textContent = formatador.format(valorFinal);
    return;
  }
  const obj = { val: 0 };
  
  anime({
    targets: obj,
    val: valorFinal,
    round: 1,
    easing: 'easeOutExpo',
    duration: duracao,
    update: function() {
      el.textContent = formatador.format(obj.val);
    }
  });
}
```

### B. Confirmação visual de sucesso (SVG Line Drawing)
Quando o envio de um formulário é confirmado com sucesso, o ícone desenha o traço usando os tokens de estado do projeto:

```javascript
// Desenho vetorial de confirmação (Checkmark SVG)
function animarCheckmarkSucesso(seletorSvgPath) {
  anime({
    targets: seletorSvgPath,
    strokeDashoffset: [anime.setDashoffset, 0],
    easing: 'cubicBezier(0.16, 1, 0.3, 1)',
    duration: 450,
    delay: 50
  });
}
```

### C. Toasts Táteis com Física de Molas (Spring Physics)
Mensagens de aviso e sucesso entram com leve amortecimento elástico:

```javascript
function animarToastEntrada(toastElement) {
  anime({
    targets: toastElement,
    translateY: [-20, 0],
    opacity: [0, 1],
    easing: 'spring(1, 80, 12, 0)', // mass, stiffness, damping, velocity
    duration: 350
  });
}
```

---

## 🚀 3. Padrões de Implementação no Modo Criativo (Landing Pages & Portfólios)

### A. Scroll Observer (Sincronização Milimétrica com Rolagem)
Anime.js v4 introduziu o `createScrollObserver`, eliminando a necessidade de plugins pagos de terceiros:

```javascript
import { animate, createScrollObserver } from 'animejs';

// Animação de revelação de cards de produto sincronizada com a rolagem
const timeline = createScrollObserver({
  target: '#hero-section',
  sync: true, // Scrub suave vinculado à barra de rolagem
  enter: 'top top',
  leave: 'bottom bottom'
});

timeline.add('.product-card', {
  y: [100, 0],
  rotateZ: [-10, 0],
  opacity: [0, 1],
  ease: 'outQuad'
});
```

### B. Grid & Wave Staggering (Efeito Onda em Matrizes de Elementos)
Criação de transições hipnóticas ao passar o mouse ou abrir menus:

```javascript
// Efeito de ondulação partindo do centro de uma grade 8x8
anime({
  targets: '.grid-cell',
  scale: [
    { value: 0.2, easing: 'easeOutSine', duration: 300 },
    { value: 1, easing: 'easeInOutQuad', duration: 600 }
  ],
  delay: anime.stagger(60, { grid: [8, 8], from: 'center' })
});
```

### C. Botões Magnéticos (Magnetic Hover Interaction)
O botão é suavemente atraído pelo cursor do mouse quando o usuário se aproxima:

```javascript
function aplicarEfeitoMagnetico(btnElement) {
  btnElement.addEventListener('mousemove', (e) => {
    const rect = btnElement.getBoundingClientRect();
    const x = e.clientX - rect.left - rect.width / 2;
    const y = e.clientY - rect.top - rect.height / 2;
    
    anime({
      targets: btnElement,
      translateX: x * 0.35,
      translateY: y * 0.35,
      easing: 'easeOutQuad',
      duration: 200
    });
  });
  
  btnElement.addEventListener('mouseleave', () => {
    anime({
      targets: btnElement,
      translateX: 0,
      translateY: 0,
      easing: 'spring(1, 90, 10, 0)',
      duration: 500
    });
  });
}
```

### D. SVG Shape Morphing (`morphTo`)
Transformação contínua entre dois caminhos vetoriais fechados:

```javascript
import { morphTo } from 'animejs';

// Transição fluida entre duas formas orgânicas
anime({
  targets: '#blob-shape',
  d: morphTo('#target-star-shape'),
  easing: 'easeInOutCubic',
  duration: 1200,
  direction: 'alternate',
  loop: true
});
```

---

## ⚡ 4. Matriz Comparativa: Quando Usar Anime.js?

| Critério | Anime.js (v4 / v3) | CSS Transitions Puro | GSAP (GreenSock) | Framer Motion |
|---|:---:|:---:|:---:|:---:|
| **Licença** | **100% MIT Livre** | Nativo | Paga para clubs / restrições | MIT |
| **Peso do Bundle** | **~12KB (Modular)** | 0KB | ~60KB+ | ~35KB+ (React) |
| **Dependência de Framework** | **Zero (Vanilla JS, Vue, React)** | Nenhuma | Nenhuma | Exige React |
| **Poder de Staggering** | **Excepcional (Grid/Matriz)** | Complexo / Manual | Excepcional | Moderado |
| **Física de Molas (Springs)** | **Sim (Nativo v4)** | Não | Sim | Sim |
| **SVG Morphing / Paths** | **Sim (Nativo v4)** | Não | Requer plugin pago | Básico |
| **Ideal Para** | **Landing pages modernas e micro-interações corporativas ricas** | Hovers simples de botões | Produções cinematográficas pesadas | Aplicações React puras |

---

## 🛡️ 5. Checklist de Boas Práticas e Core Web Vitals (CWV)

Ao aplicar Anime.js em qualquer projeto:
- [ ] **Aceleração por GPU:** Animar predominantemente `transform` (`translateX`, `translateY`, `scale`, `rotate`) e `opacity`. NUNCA animar `width`, `height`, `top`, `left` ou `margin` para prevenir *Layout Thrashing* e quedas de FPS.
- [ ] **Prefers-Reduced-Motion:** Sempre fornecer contingência para usuários sensíveis a movimento quando aplicável em sites públicos.
- [ ] **Isolamento de Escopo:** Em SPAs ou dashboards dinâmicos, pausar e destruir timelines órfãs ao trocar de visualização para evitar vazamentos de memória.
- [ ] **Tempo de Resposta:** No balcão transacional, animações de feedback não devem ultrapassar 300ms.
