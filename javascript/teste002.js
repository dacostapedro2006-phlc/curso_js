function verificarIdade() {
    let idade = parseInt(document.getElementById("idade").value);
    let fundo = document.body;
    let msg = document.getElementById("mensagem");

    if (isNaN(idade)) {
        msg.style.color = "orange";
        msg.style.fontSize = "25px";
        msg.innerHTML = "Digite uma idade válida!";
        return;
    }

    if (idade < 18) {
        fundo.style.backgroundColor = "lightblue";
        msg.style.color = "red";
        msg.style.fontSize = "30px";
        msg.innerHTML = "Você é menor de idade.";
    } else {
        fundo.style.backgroundColor = "lightgreen";
        msg.style.color = "blue";
        msg.style.fontSize = "30px";
        msg.innerHTML = "Você é maior de idade.";
    }
}