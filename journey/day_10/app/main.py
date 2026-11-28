# import os
# import json
# import redis
# from fastapi import FastAPI,  HTTPException
# from pydantic import BaseModel, Field

# app = FastAPI(title = "ML model evaluation API")

# REDIS_URL = os.getenv(
#     "REDIS_URL",
#     "redis://localhost:6379/0"
# )

# redis_client = redis.Redis.from_url(
#     REDIS_URL,
#     decode_responses=True
# )

# @app.get("/redis-health")
# def redis_health():
#     redis_client.ping()

#     return {
#         "redis": "connected"
#     }


# class ModelRequest(BaseModel):
#     name: str = Field(..., min_length=1)
#     accuracy: float = Field(..., ge=0,le=1)
#     latency: float= Field(..., ge=0)


# @app.get("/")
# def health_check():
#     return{
#         "status": "healthy"
#     }


# @app.post("/evaluate")
# def evaluate_model(model: ModelRequest):
#     failure_reasons = []

#     if model.accuracy < 0.90:
#         failure_reasons.append(
#             "Accuracy must be 0.90"
#         )
#     if model.latency > 200:
#         failure_reasons.append(
#             "Latency must be at most 200 milliseconds"
#         )

#     if failure_reasons:
#         result = {
#             "model": model.name,
#             "status": "FAILED",
#             "accuracy": model.accuracy,
#             "latency": model.latency,
#             "failure_reasons": failure_reasons
#         }

#     else:
#         result = {
#             "model": model.name,
#             "status": "PASSED",
#             "accuracy": model.accuracy,
#             "latency": model.latency,
#             "message": "Model passed all evaluation checks"
#         }

#     redis_client.set(
#         model.name,
#         json.dumps(result)
#     )

#     return result

# @app.get("/results/{model_name}")
# def get_model_result(model_name: str):

#     result = redis_client.get(model_name)

#     if result is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Model evaluation result not found"
#         )

#     return json.loads(result)


# #merge intervals program

# intervals = [[1,3], [2,6], [8,10], [15,18]]
# def merge_intervals(intervals):
#     intervals.sort()
#     result =[]
#     for start, end in intervals:
#         if not result or start > result[-1][1]:
#             result.append([start, end])
#         else:
#             result[-1][1] = max(result[-1][1], end)
#     return result

# print(merge_intervals(intervals))


# k most frequent elements
import heapq
nums = [1,1,1,2,2,3]
k = 2
dicts = {}

def k_frequent_elements(nums, k):
    for num in nums:
        if num in dicts:
            dicts[num]+=1
        else:
            dicts[num]=1

    heap=[]

    for num,count in dicts.items():
        heapq.heappush(heap,(count,num))

        if len(heap)>k:
            heapq.heappop(heap)

    result =[]

    while heap:
        count,num = heapq.heappop(heap)
        result.append(num)

    return result

print(k_frequent_elements(nums, k))