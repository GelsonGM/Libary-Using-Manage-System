const API = "http://127.0.0.1:8000/api";

// Função geral: faz o pedido, lê o JSON e transforma erros em mensagens claras.
async function pedir(caminho, opcoes) {
  let resposta;
  try {
    resposta = await fetch(`${API}${caminho}`, opcoes);
  } catch {
    throw new Error("Não foi possível ligar ao servidor.");
  }
  const dados = await resposta.json().catch(() => ({}));
  if (!resposta.ok) {
    throw new Error(
      dados.erro || `Erro ao falar com o servidor (${resposta.status}).`,
    );
  }
  return dados;
}

// Envia um POST com corpo JSON
function enviar(caminho, corpo) {
  return pedir(caminho, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(corpo),
  });
}

export async function listarItens(termo = "") {
  const dados = await pedir(`/itens/?q=${encodeURIComponent(termo)}`);
  return dados.itens;
}

export async function listarLeitores() {
  const dados = await pedir("/leitores/");
  return dados.leitores;
}

export async function listarAtrasados() {
  const dados = await pedir("/atrasos/");
  return dados.atrasados;
}

export async function listarEmprestimosAbertos() {
  const dados = await pedir("/emprestimos/abertos/");
  return dados.emprestimos;
}

export function emprestar(codigoItem, idLeitor) {
  return enviar("/emprestimos/", {
    codigo_item: codigoItem,
    id_leitor: idLeitor,
  });
}

export function devolver(codigoItem) {
  return enviar("/devolucoes/", { codigo_item: codigoItem });
}

// Para o passo seguinte (formulários de registo)
export function registarItem(dados) {
  return enviar("/itens/novo/", dados);
}

export function registarLeitor(dados) {
  return enviar("/leitores/novo/", dados);
}
