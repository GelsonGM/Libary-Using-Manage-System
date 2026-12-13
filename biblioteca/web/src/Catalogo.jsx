import { useEffect, useState } from "react";
import { listarItens } from "./api";

export default function Catalogo({ versao }) {
  const [itens, setItens] = useState([]);
  const [termo, setTermo] = useState("");
  const [erro, setErro] = useState("");

  useEffect(() => {
    let ativo = true;
    listarItens(termo)
      .then((dados) => {
        if (ativo) {
          setItens(dados);
          setErro("");
        }
      })
      .catch((e) => {
        if (ativo) setErro(e.message);
      });
    return () => {
      ativo = false;
    };
  }, [termo, versao]);

  return (
    <section>
      <input
        className="pesquisa"
        type="text"
        placeholder="Pesquisar por título ou código"
        value={termo}
        onChange={(e) => setTermo(e.target.value)}
      />

      {erro && <p className="erro">{erro}</p>}
      {!erro && itens.length === 0 && (
        <p className="vazio">Nenhum item encontrado.</p>
      )}

      {!erro && itens.length > 0 && (
        <div className="rolagem">
          <table className="tabela">
            <thead>
              <tr>
                <th>#</th>
                <th>Título</th>
                <th>Tipo</th>
                <th>Código</th>
                <th>Estado</th>
              </tr>
            </thead>
            <tbody>
              {itens.map((item, i) => (
                <tr key={item.codigo}>
                  <td>
                    <span className="num">{i + 1}</span>
                  </td>
                  <td>
                    <strong>{item.titulo}</strong>
                  </td>
                  <td>
                    <span className={`selo tipo-${item.tipo.toLowerCase()}`}>
                      {item.tipo}
                    </span>
                  </td>
                  <td>{item.codigo}</td>
                  <td>
                    <span
                      className={`etiqueta ${item.disponivel ? "livre" : "emprestado"}`}
                    >
                      {item.disponivel ? "Disponível" : "Emprestado"}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
