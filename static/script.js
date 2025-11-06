async function gerarTexto() {
    const tema = document.getElementById('tema').value;
    const respostaDiv = document.getElementById('resposta');
    respostaDiv.innerHTML = "⏳ Gerando fala, aguarde...";

    const resposta = await fetch('/gerar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tema: tema })
    });

    const dados = await resposta.json();
    respostaDiv.innerHTML = `<p>${dados.resposta}</p>`;
}