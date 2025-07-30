function ativarCampos() {
    const usarAleatorio = document.getElementById("aleatorio").checked; // se verdade
    document.getElementById("formulario__prencher-aleatorio").style.display = usarAleatorio ? "block" : "none"; 
    document.getElementById("prencher__manual").style.display = usarAleatorio ? "none" : "block";
}