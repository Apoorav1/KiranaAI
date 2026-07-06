"""Data-source connector endpoints: catalog, lifecycle, sync, CSV upload."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.connectors import (
    ConnectionTestResult,
    ConnectorInstanceInfo,
    ConnectorService,
    ConnectorSpec,
    CsvUploadConnector,
    SyncResult,
)
from app.deps import AppServices, get_services

router = APIRouter(prefix="/connectors", tags=["connectors"])


def get_connector_service(services: AppServices = Depends(get_services)) -> ConnectorService:
    return services.connectors


class CreateConnectorRequest(BaseModel):
    type_id: str
    name: str
    config: dict[str, Any] = Field(default_factory=dict)


class CsvUploadRequest(BaseModel):
    name: str
    filename: str = "upload.csv"
    content: str  # raw CSV text


class CsvUploadResponse(BaseModel):
    connector: ConnectorInstanceInfo
    rows_parsed: int
    sync: SyncResult


@router.get("/catalog")
async def connector_catalog(service: ConnectorService = Depends(get_connector_service)) -> list[ConnectorSpec]:
    return service.catalog()


@router.get("")
async def list_connectors(service: ConnectorService = Depends(get_connector_service)) -> list[ConnectorInstanceInfo]:
    return service.list_instances()


@router.post("", status_code=201)
async def create_connector(
    request: CreateConnectorRequest,
    service: ConnectorService = Depends(get_connector_service),
) -> ConnectorInstanceInfo:
    try:
        return await service.create_instance(request.type_id, request.name, request.config)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/{connector_id}", status_code=204)
async def delete_connector(connector_id: str, service: ConnectorService = Depends(get_connector_service)) -> None:
    try:
        service.delete_instance(connector_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Connector not found") from exc


@router.post("/{connector_id}/test")
async def test_connector(
    connector_id: str, service: ConnectorService = Depends(get_connector_service)
) -> ConnectionTestResult:
    try:
        return await service.test(connector_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Connector not found") from exc


@router.post("/{connector_id}/sync")
async def sync_connector(connector_id: str, service: ConnectorService = Depends(get_connector_service)) -> SyncResult:
    try:
        return await service.sync(connector_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Connector not found") from exc


@router.post("/upload", status_code=201)
async def upload_csv(
    request: CsvUploadRequest, service: ConnectorService = Depends(get_connector_service)
) -> CsvUploadResponse:
    rows = CsvUploadConnector.parse_csv(request.content)
    if not rows:
        raise HTTPException(status_code=400, detail="No rows could be parsed from the file")
    info = await service.create_instance("csv-upload", request.name, {"filename": request.filename})
    connector = service.get_connector(info.id)
    assert isinstance(connector, CsvUploadConnector)
    connector.load_rows(rows)
    sync = await service.sync(info.id)
    # The pre-upload connection test ran before rows were loaded; refresh status.
    await service.test(info.id)
    instances = {instance.id: instance for instance in service.list_instances()}
    return CsvUploadResponse(connector=instances[info.id], rows_parsed=len(rows), sync=sync)


@router.get("/activity")
async def connector_activity(
    limit: int = 50, service: ConnectorService = Depends(get_connector_service)
) -> list[dict[str, Any]]:
    return service.activity(limit=limit)
