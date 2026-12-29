from pipeline.generation.generate import _java_fix_longs, _rust_fix_file_uploads


def test_java_long_generation():
    source = """class Example {
  private Long limit = 100;

  void validate() {
    if (jsonObj.get("statusID") != null) {
      Long.validateJsonElement(jsonObj.get("statusID"));
    }
  }
}
"""

    assert (
        _java_fix_longs(source)
        == """class Example {
  private Long limit = 100L;

  void validate() {
    if (jsonObj.get("statusID") != null) {
      if (!jsonObj.get("statusID").isJsonPrimitive()) {
        throw new IllegalArgumentException(
            String.format(
                "Expected the field `statusID` to be a primitive type in the JSON string but got `%s`",
                jsonObj.get("statusID").toString()));
      }
    }
  }
}
"""
    )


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
