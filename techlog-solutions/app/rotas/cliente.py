from fastapi import APIRouter
from app.modelos.cliente import Cliente, ClienteCreate, ClienteUpdate
from app.modelos.ClienteRepositorio import ClienteRepositorio
from fastapi import HTTPException

router = APIRouter(
    prefix="/clientes",
)

repositorio = ClienteRepositorio()
repositorio.create_table()

@router.get("/list", response_model=list[Cliente])
async def listar_clientes():
    return repositorio.listar()


@router.get("/select/{cliente_id}",  response_model= Cliente | None)
async def obter_cliente(cliente_id: int):
    try:
        cliente = repositorio.buscar_por_id(cliente_id)
        if cliente:
            return cliente
        return None
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/insert", response_model=bool)
async def cadastrar(cliente: ClienteCreate):
    try:
        repositorio.inserir(
            cliente.nome,
            cliente.telefone,
            cliente.email
        )
        return True
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
@router.delete("/delete/{cliente_id}", response_model = bool)
async def deletar(cliente_id: int):
    try:
        repositorio.excluir(cliente_id)
        return True
    except Exception as e:
        raise HTTPException(
            status_code= 500,
            detail=str(e)
        )
    

@router.put("/put/{cliente_id}", response_model = bool)
async def atualizar(cliente_id: int, cliente: ClienteUpdate):
    try:
        repositorio.atualizar(cliente_id, cliente.nome, cliente.telefone, cliente.email)
        return True
    except Exception as e:
        raise HTTPException(
            status_code= 500,
            detail=str(e)
        )

