function ativarCampos() {
    const usarAleatorio = document.getElementById("aleatorio").checked;
    document.getElementById("formulario__prencher-aleatorio").style.display = usarAleatorio ? "block" : "none";
    document.getElementById("prencher__manual").style.display = usarAleatorio ? "none" : "block";
}

document.getElementById("formulario").addEventListener("submit", function(event) {
    const usarAleatorio = document.getElementById("aleatorio").checked;
    const numerosInput = document.querySelector("input[name='numeros']").value.trim();
    const qtd = document.querySelector("input[name='qtd']").value.trim();
    const minimo = document.querySelector("input[name='minimo']").value.trim();
    const maximo = document.querySelector("input[name='maximo']").value.trim();

    if (!usarAleatorio) {
        // Modo manual
        if (numerosInput === "") {
            alert("Por favor, digite os números ou ative o modo aleatório.");
            event.preventDefault();
            return;
        }
    } else {
        // Modo aleatório
        if (qtd === "" || minimo === "" || maximo === "") {
            alert("Preencha todos os campos do modo aleatório.");
            event.preventDefault();
            return;
        }

        const qtdNum = parseInt(qtd);
        const minNum = parseInt(minimo);
        const maxNum = parseInt(maximo);

        if (isNaN(qtdNum) || isNaN(minNum) || isNaN(maxNum)) {
            alert("Digite apenas números válidos no modo aleatório.");
            event.preventDefault();
            return;
        }

        if (qtdNum <= 0) {
            alert("A quantidade deve ser maior que zero.");
            event.preventDefault();
            return;
        }

        if (minNum > maxNum) {
            alert("O valor mínimo não pode ser maior que o valor máximo.");
            event.preventDefault();
            return;
        }
    }
});


