function buscar(){
      var cep= document.getElementById('cep').value;
    var url="https://viacep.com.br/ws/"+cep+"/json";

    fetch(url)
    .then(response => response.json())
    .then(dados => {
      if(dados.erro){ 
          document.getElementById('resultado').textContent ="Cep Não encontrado!";
      }else{
        document.getElementById('resultado').innerHTML =
       '<strong> Cidade </strong> '+dados.localidade + '<br>'
       + '<strong> Cep: </strong>'+ dados.cep + '<br>'
       + '<strong> Logradouro: </strong>'+ dados.logradouro + '<br>'
       + '<strong> Complemento: </strong>'+ dados.complemento + '<br>'
       + '<strong> Bairro: </strong>'+ dados.bairro + '<br>'
       + '<strong> Estado: </strong>'+ dados.estado + '<br>'
       + '<strong> Região: </strong>'+ dados.regiao + '<br>'

      }
} )
}
