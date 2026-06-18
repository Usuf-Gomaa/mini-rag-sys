from enum import Enum 

class ResponseSignal(Enum):

    FILE_VALIDATED_SUCCESS = "file validate_successfully"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_SIZE_EXCEEDED = "file_size_exceded"
    FILE_UPLOADED_SUCCESS = "file_upload_success"
    FILE_UPLOAD_FAILED = "file_upload_failed" 
    PROCESSING_FAILED = "processing failed"
    PROCESSING_SUCCESS = "processing success"
    NO_FILES_ERROR = "not_found_files"
    FILE_ID_ERROR = "no_file_found_with_this_id"