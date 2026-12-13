import { useState } from "react";
import { registarLeitor } from "./api";

const vazio = { id_leitor: "", nome: "", contacto: "" };

export default function RegistarLeitor({ aoAlterar }) {
  const [valores, setValores] = useState(vazio);
  const [mensagem, setMensagem] = useState(null);

  function alterar(nome, valor) {
    setValores((anteriores) => ({ ...anteriores, [nome]: valor }));
  }

  async function submeter(evento) {
    evento.preventDefault();
    try {
      const criado = await registarLeitor(valores);
      setMensagem({ tipo: "ok", texto: `Leitor "${criado.nome}" registado.` });
      setValores(vazio);
      aoAlterar();
    } catch (e) {
      setMensagem({ tipo: "erro", texto: e.message });
    }
  }

  return (
    <section className="painel">
      <form className="formulario" onSubmit={submeter}>
        <label>
          Id do leitor
          <input
            type="text"
            value={valores.id_leitor}
            onChange={(e) => alterar("id_leitor", e.target.value)}
          />
        </label>

        <label>
          Nome
          <input
            type="text"
            value={valores.nome}
            onChange={(e) => alterar("nome", e.target.value)}
          />
        </label>

        <label>
          Contacto
          <input
            type="text"
            value={valores.contacto}
            onChange={(e) => alterar("contacto", e.target.value)}
          />
        </label>

        <div className="botoes">
          <button type="submit" className="botao">
            Registar leitor
          </button>
        </div>
      </form>

      {mensagem && (
        <p className={mensagem.tipo === "ok" ? "ok" : "erro"}>{mensagem.texto}</p>
      )}
    </section>
  );
}