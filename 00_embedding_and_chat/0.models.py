from base_client import client

models = client.models.list()

models_list = list(models)
print(f"可用模型数量: {len(models_list)}")

# 遍历模型列表，打印每个模型的 ID
for model in models_list:
    print(model.id)