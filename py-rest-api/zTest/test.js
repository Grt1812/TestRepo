fetch('https://5tsfval0w0.execute-api.eu-north-1.amazonaws.com/prod/empl?id=b25f8c24-174f-4137-892d-f33cdab45f99', {
    method: 'GET'
}).then(res => res.json())
  .then(res => {
    console.log(res)
  })