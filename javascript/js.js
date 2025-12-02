const botoes = document.querySelectorAll('.btn');
const resultado = document.getElementById('resultado');
const escolhas = document.getElementById('escolhas');
const reiniciar = document.getElementById('reiniciar');

function escolhaComputador() {
    const opcoes = ["pedra", "papel", "tesoura"];
    return opcoes[Math.floor(Math.random() * 3)];
}

function jogar(usuario, computador) {
    if (usuario === computador) return "Empate!";
    
    if (
        (usuario === "pedra" && computador === "tesoura") ||
        (usuario === "papel" && computador === "pedra") ||
        (usuario === "tesoura" && computador === "papel")
    ) {
        return "Você venceu! 🎉";
    }

    return "Você perdeu 😢";
}

botoes.forEach(btn => {
    btn.addEventListener("click", () => {
        const usuario = btn.dataset.escolha;
        const computador = escolhaComputador();
        const resultadoFinal = jogar(usuario, computador);

        resultado.textContent = resultadoFinal;
        escolhas.textContent = `Você escolheu ${usuario} | Computador escolheu ${computador}`;
    });
});

reiniciar.addEventListener("click", () => {
    resultado.textContent = "Escolha uma opção...";
    escolhas.textContent = "";
});
