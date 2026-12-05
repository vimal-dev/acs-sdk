import asyncio
import logging
from unittest.mock import AsyncMock, Mock

import httpx
import pytest

from acs_sdk.exceptions import CloudStackAPIError
from acs_sdk.schemas.request.virtual_machine import ResetSSHKeyForVirtualMachineRequest
from acs_sdk.services.virtual_machine import VirtualMachine

# CloudStack replies to resetSSHKeyForVirtualMachine under this mixed-case key.
RESET_SSHKEY_ENVELOPE = "resetSSHKeyforvirtualmachineresponse"


def _status_error(status: int, body: dict) -> httpx.HTTPStatusError:
    request = httpx.Request("GET", "https://cs.example.com/client/api")
    response = httpx.Response(status, json=body, request=request)
    return httpx.HTTPStatusError("error", request=request, response=response)


def _error_body() -> dict:
    return {
        RESET_SSHKEY_ENVELOPE: {
            "errorcode": 431,
            "cserrorcode": 4350,
            "errortext": "Unable to find SSH keypair 'missing'",
        }
    }


def _assert_no_envelope_mismatch(caplog):
    assert not [r for r in caplog.records if "envelope mismatch" in r.getMessage()]


def _assert_cloudstack_error(err: CloudStackAPIError):
    assert err.error_code == 4350
    assert err.status_code == 431
    assert err.error_text == "Unable to find SSH keypair 'missing'"


def test_reset_sshkey_for_vm_parses_response(caplog):
    client = Mock()
    client.call.return_value = {RESET_SSHKEY_ENVELOPE: {"id": "vm-1", "jobid": "job-1"}}
    svc = VirtualMachine(client=client)
    payload = ResetSSHKeyForVirtualMachineRequest(id="vm-1", keyPair="my-key")

    with caplog.at_level(logging.WARNING):
        response = svc.reset_sshkey_for_vm(payload)

    assert response.data == {"id": "vm-1", "jobid": "job-1"}
    client.call.assert_called_once_with(
        "resetSSHKeyForVirtualMachine", payload.model_dump(exclude_none=True)
    )
    _assert_no_envelope_mismatch(caplog)


def test_reset_sshkey_for_vm_async_parses_response(caplog):
    client = Mock()
    client.call_async = AsyncMock(
        return_value={RESET_SSHKEY_ENVELOPE: {"id": "vm-1", "jobid": "job-2"}}
    )
    svc = VirtualMachine(client=client)
    payload = ResetSSHKeyForVirtualMachineRequest(id="vm-1", keyPair="my-key")

    with caplog.at_level(logging.WARNING):
        response = asyncio.run(svc.reset_sshkey_for_vm_async(payload))

    assert response.data == {"id": "vm-1", "jobid": "job-2"}
    client.call_async.assert_awaited_once_with(
        "resetSSHKeyForVirtualMachine", payload.model_dump(exclude_none=True)
    )
    _assert_no_envelope_mismatch(caplog)


def test_reset_sshkey_for_vm_raises_cloudstack_error(caplog):
    client = Mock()
    client.call.side_effect = _status_error(431, _error_body())
    svc = VirtualMachine(client=client)

    with caplog.at_level(logging.WARNING), pytest.raises(CloudStackAPIError) as exc_info:
        svc.reset_sshkey_for_vm(ResetSSHKeyForVirtualMachineRequest(id="vm-1", keyPair="missing"))

    _assert_cloudstack_error(exc_info.value)
    _assert_no_envelope_mismatch(caplog)


def test_reset_sshkey_for_vm_async_raises_cloudstack_error(caplog):
    client = Mock()
    client.call_async = AsyncMock(side_effect=_status_error(431, _error_body()))
    svc = VirtualMachine(client=client)

    with caplog.at_level(logging.WARNING), pytest.raises(CloudStackAPIError) as exc_info:
        asyncio.run(
            svc.reset_sshkey_for_vm_async(
                ResetSSHKeyForVirtualMachineRequest(id="vm-1", keyPair="missing")
            )
        )

    _assert_cloudstack_error(exc_info.value)
    _assert_no_envelope_mismatch(caplog)
