import { useEffect, useState } from "react";
import { devolver, emprestar, listarItens, listarLeitores } from "./api";

export default function Operacoes({ versao, aoAlterar }) {
  const [itens, setItens] = useState([]);
  const [leitores, setLeitores] = useState([]);
  const [codigoItem, setCodigoItem] = useState("");
  const [idLeitor, setIdLeitor] = useState("");
  const [mensagem, setMensagem] = useState(null); // { tipo: "ok" | "erro", texto }

  useEffect(() => {
    let ativo = true;
    Promise.all([listarItens(), listarLeitores()])
      .then(([i, l]) => {
        if (ativo) {
          setItens(i);
          setLeitores(l);
        }
      })
      .catch((e) => {
        if (ativo) setMensagem({ tipo: "erro", texto: e.message });
      });
    return () => {
      ativo = false;
    };
  }, [versao]);

  // corre a acção; mostra o sucesso ou a mensagem de erro da API (409, 404, 400)
  async function executar(acao, textoOk) {
    try {
      await acao();
      setMensagem({ tipo: "ok", texto: textoOk });
      aoAlterar();
    } catch (e) {
      setMensagem({ tipo: "erro", texto: e.message });
    }
  }

  return (
    <section className="painel">
      <div className="formulario">
        <label>
          Item
          <select
            value={codigoItem}
            onChange={(e) => setCodigoItem(e.target.value)}
          >
            <option value="">Escolha um item</option>
            {itens.map((item) => (
              <option key={item.codigo} value={item.codigo}>
                {item.titulo} ({item.disponivel ? "disponível" : "emprestado"})
              </option>
            ))}
          </select>
        </label>

        <label>
          Leitor
          <select
            value={idLeitor}
            onChange={(e) => setIdLeitor(e.target.value)}
          >
            <option value="">Escolha um leitor</option>
            {leitores.map((leitor) => (
              <option key={leitor.id_leitor} value={leitor.id_leitor}>
                {leitor.nome}
              </option>
            ))}
          </select>
        </label>

        <div className="botoes">
          <button
            type="button"
            className="botao"
            disabled={!codigoItem || !idLeitor}
            onClick={() =>
              executar(
                () => emprestar(codigoItem, idLeitor),
                "Empréstimo registado.",
              )
            }
          >
            Emprestar
          </button>
          <button
            type="button"
            className="botao secundario"
            disabled={!codigoItem}
            onClick={() =>
              executar(() => devolver(codigoItem), "Devolução registada.")
            }
          >
            Devolver
          </button>
        </div>
      </div>

      {mensagem && (
        <p className={mensagem.tipo === "ok" ? "ok" : "erro"}>
          {mensagem.texto}
        </p>
      )}
    </section>
  );
}
