## Adding new routes

In `nginx.template.conf`, add an upstream directive with your backend suffix and the route in the map block.

```
  upstream ecs_qa_ai {
    server $BACKEND_URL-ai:80;
  }

  upstream ecs_qa_model {
    server $BACKEND_URL-model:80;
  }

  upstream my_new_route {
    server $BACKEND_URL-new:80;
  }

  map ${DOLLAR}uri ${DOLLAR}service {
    default                   "";
    ~^/qa/ai(/|${DOLLAR})     ecs_qa_ai;
    ~^/qa/model(/|${DOLLAR})  ecs_qa_model;
    ~^/qa/new(/|${DOLLAR})    my_new_route;
  }
```

## Development in ECS

For quick testing in the ECS environment, without going through the gitlab pipeline

1. SSM into the instance e.g. `asg-aiss-gptl-dev-app-sal-qnaauth`
2. docker exec into `ecr-aiss-gptl-sal-qnanginx` as root:

    `docker exec -it -u 0 <container id> sh`

3. Edit file `/etc/nginx/nginx.conf`
4. Reload nginx: `nginx -s reload`
