from pipeline.generation.generate import _rust_fix_file_uploads


def test_rust_required_file_upload():
    source = """pub async fn upload(uploadfile: std::path::PathBuf) {
    // TODO: support file upload for 'uploadfile' parameter
}
"""

    assert (
        _rust_fix_file_uploads(source)
        == """pub async fn upload(uploadfile: std::path::PathBuf) {
    let local_var_part = reqwest::multipart::Part::file(uploadfile).await?;
    local_var_form = local_var_form.part("uploadfile", local_var_part);
}
"""
    )
