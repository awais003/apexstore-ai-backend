from typing import Literal

from ninja import File, Form
from ninja.files import UploadedFile
from ninja_extra import ControllerBase, api_controller, route
from ninja_jwt.authentication import JWTAuth

from apps.core.api.schema.media_upload import MediaUploadResponseSchema
from apps.core.application.usecase.upload_media_usecase import UploadMediaUsecase
from apps.core.exceptions import AppError
from apps.core.infrastracture.adapters.media_storage_adapter import MediaStorageAdapter
from apps.core.utils.app_utils import error_response, success_response


@api_controller("/media", tags="Core")
class MediaController(ControllerBase):

    @route.post("/upload", auth=JWTAuth())
    def upload_media(
        self,
        file: UploadedFile = File(...),  # type: ignore
        type: Literal["product", "user", "category"] = Form("product"),  # type: ignore
    ):
        usecase = UploadMediaUsecase(media_storage=MediaStorageAdapter())
        try:
            result = usecase.execute(content=file.read(), filename=file.name, type=type)  # type: ignore

            response_schema = MediaUploadResponseSchema(**result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())
