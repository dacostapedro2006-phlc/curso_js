const canvas = document.getElementById("tela");
const ctx = canvas.getContext("2d");

let x = 50; 
let y = 200;
let dx = 3;         // velocidade no eixo X
let raio = 30;

let cor = "rgb(0, 100, 255)";
let corR = 0;

// Detectar clique para mudar a cor
canvas.addEventListener("click", () => {
    corR = Math.floor(Math.random() * 255);
    cor = `rgb(${corR}, 50, 255)`;
});

// Função principal da animação
function animar() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);  // limpa a tela

    // Atualiza posição
    x += dx;

    // Inverter direção ao bater nas paredes
    if (x + raio > canvas.width || x - raio < 0) {
        dx = -dx;
    }

    // Mudar cor com tempo
    corR = (corR + 3) % 255;
    cor = `rgb(${corR}, 50, 255)`;

    // Desenhar círculo
    ctx.beginPath();
    ctx.arc(x, y, raio, 0, Math.PI * 2);
    ctx.fillStyle = cor;
    ctx.fill();

    // Loop da animação
    requestAnimationFrame(animar);
}

// Início
animar();
