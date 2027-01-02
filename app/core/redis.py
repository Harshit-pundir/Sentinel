import redis
import json

redis_client = redis.Redis(host = "localhost" , port= 6379 , db = 0  , decode_responses= True)

def set_metrics_cache(agent_id, metrics):
    key = f"agent:{agent_id}:metrics"
    data = json.dumps(metrics)
    redis_client.set(key , data , ex=60)

def get_metrics_cache(agent_id):
    key = f"agent:{agent_id}:metrics"
    try:
        data = redis_client.get(key)
        if data is None:
            return None
        return json.loads(data)

    except redis.exceptions.RedisError:
        return None

def delete_metrics_cache(agent_id):
    key = f"agent:{agent_id}:metrics"
    redis_client.delete(key)

def rate_limit(agent_id):
    key = f"agent:{agent_id}:requests"
    count = redis_client.incr(key)

    if(count == 1):
        redis_client.expire(key,60)
    elif count > 10: return False
    return True    