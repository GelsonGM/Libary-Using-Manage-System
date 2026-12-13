import { useState } from "react";
import { registarItem } from "./api";

// campos específicos de cada tipo; "numero" converte o texto em número antes de enviar
const camposPorTipo = {
  Livro: [
    { nome: "autor", rotulo: "Autor" },
    { nome: "isbn", rotulo: "ISBN" },
  ],
  Revista: [
    { nome: "numero_edicao", rotulo: "Número da edição", numero: true },
    { nome: "editora", rotulo: "Editora" },
  ],
  DVD: [
    { nome: "duracao_min", rotulo: "Duração (minutos)", numero: true },
    { nome: "realizador", rotulo: "Realizador" },
  ],
};

const prazos = { Livro: 30, Revista: 10, DVD: 10 };

const vazio = {
  codigo: "",
  titulo: "",
  autor: "",
  isbn: "",
  numero_edicao: "",
  editora: "",
  duracao_min: "",
  realizador: "",
};

export default function RegistarItem({ aoAlterar }) {
  const [tipo, setTipo] = useState("Livro");
  const [valores, setValores] = useState(vazio);
  const [mensagem, setMensagem] = useState(null); // { tipo: "ok" | "erro", texto }

  function alterar(nome, valor) {
    setValores((anteriores) => ({ ...anteriores, [nome]: valor }));
  }

  async function submeter(evento) {
    evento.preventDefault();

    // monta o corpo do pedido: campos comuns + os do tipo escolhido
    const dados = { tipo, codigo: valores.codigo, titulo: valores.titulo };
    for (const campo of camposPorTipo[tipo]) {
      const texto = valores[campo.nome];
      dados[campo.nome] = campo.numero ? (texto === "" ? null : Number(texto)) : texto;
    }

    try {
      const criado = await registarItem(dados);
      setMensagem({ tipo: "ok", texto: `${criado.tipo} "${criado.titulo}" registado.` });
      setValores(vazio);
      aoAlterar();
    } catch (e) {
      // mostra a mensagem do núcleo (código repetido, título vazio, duração inválida...)
      setMensagem({ tipo: "erro", texto: e.message });
    }
  }

  return (
    <section className="painel">
      <form className="formulario" onSubmit={submeter}>
        <label>
          Tipo
          <select value={tipo} onChange={(e) => setTipo(e.target.value)}>
            <option value="Livro">Livro</option>
            <option value="Revista">Revista</option>
            <option value="DVD">DVD</option>
          </select>
        </label>
        <p className="dica">Prazo de devolução: {prazos[tipo]} dias</p>

        <label>
          Código
          <input
            type="text"
            value={valores.codigo}
            onChange={(e) => alterar("codigo", e.target.value)}
          />
        </label>

        <label>
          Título
          <input
            type="text"
            value={valores.titulo}
            onChange={(e) => alterar("titulo", e.target.value)}
          />
        </label>

        {camposPorTipo[tipo].map((campo) => (
          <label key={campo.nome}>
            {campo.rotulo}
            <input
              type={campo.numero ? "number" : "text"}
              value={valores[campo.nome]}
              onChange={(e) => alterar(campo.nome, e.target.value)}
            />
          </label>
        ))}

        <div className="botoes">
          <button type="submit" className="botao">
            Registar {tipo}
          </button>
        </div>
      </form>

      {mensagem && (
        <p className={mensagem.tipo === "ok" ? "ok" : "erro"}>{mensagem.texto}</p>
      )}
    </section>
  );
}

