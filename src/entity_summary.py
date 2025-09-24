import json
import re



def find_optimal(entites_hints, entities_scores):
    first_entity = None
    second_entity = None
    first_score = 1
    second_score = 1
    match = False
    if len(entites_hints.entities) == len(entities_scores):
        if len(entites_hints.entities) == 2:
            first_entity = list(entites_hints.entities.values())[0].name
            second_entity = list(entites_hints.entities.values())[1].name
        for entity_hint in entites_hints.entities:
            if entity_hint not in entities_scores:
                break
            if entities_scores[entity_hint] <= first_score:
                first_score = entities_scores[entity_hint]
                first_entity = entity_hint
        
        for entity_hint in entites_hints.entities:
            if entity_hint not in entities_scores:
                break
            if entities_scores[entity_hint] <= second_score and entity_hint != first_entity:
                second_score = entities_scores[entity_hint]
                second_entity = entity_hint   
        match = True  
    else:
        print("no match! But you can review again!")
    

    return first_entity, second_entity, match 

def find_alter_optimal(entites_hints, entities_scores):
    first_entity = None
    second_entity = None
    first_score = 0
    second_score = 0
    match = False
    if len(entites_hints.entities) == len(entities_scores):
        if len(entites_hints.entities) == 2:
            first_entity = list(entites_hints.entities.values())[0].name
            second_entity = list(entites_hints.entities.values())[1].name
        for entity_hint in entites_hints.entities:
            if entity_hint not in entities_scores:
                break
            if entities_scores[entity_hint] >= first_score:
                first_score = entities_scores[entity_hint]
                first_entity = entity_hint
        
        for entity_hint in entites_hints.entities:
            if entity_hint not in entities_scores:
                break
            if entities_scores[entity_hint] >= second_score and entity_hint != first_entity:
                second_score = entities_scores[entity_hint]
                second_entity = entity_hint   
        match = True  
    else:
        print("no match! But you can review again!")
    

    return first_entity, second_entity, match 


def llama_find_optimal(entities_hints, entities_scores):
    # Initialize variables to store the optimal entities
    first_entity = None
    second_entity = None
    match = False

    # Ensure the length of entities_hints matches the length of entities_scores
    if len(entities_hints) != len(entities_scores):
        return first_entity, second_entity, match
    
    # Sort entities based on scores in ascending order
    sorted_entities = sorted(entities_scores.items(), key=lambda x: x[1])

    # Iterate through sorted entities to find the two with the lowest scores
    for entity, score in sorted_entities:
        if entity in entities_hints:
            if first_entity is None:
                first_entity = entity
                first_score = score
            elif second_entity is None:
                second_entity = entity
                second_score = score
                match = True
                break



    return first_entity, second_entity, match


def llama_alter_find_optimal(entities_hints, entities_scores):
    # Initialize variables to store the optimal entities
    first_entity = None
    second_entity = None
    match = False

    # Ensure the length of entities_hints matches the length of entities_scores
    if len(entities_hints) != len(entities_scores):
        return first_entity, second_entity, match
    
    # Sort entities based on scores in descending order
    sorted_entities = sorted(entities_scores.items(), key=lambda x: x[1], reverse=True)

    # Iterate through sorted entities to find the two with the highest scores
    for entity, score in sorted_entities:
        if entity in entities_hints:
            if first_entity is None:
                first_entity = entity
                first_score = score
            elif second_entity is None:
                second_entity = entity
                second_score = score
                match = True
                break

    return first_entity, second_entity, match


def llm_find_optimal(hints_list, score_list):
    """
    根据 hints_list 和 score_list 找到分数最低的两个实体。
    
    参数:
        hints_list (list): 每个元素是一个元组 (title, hints)，表示实体及其提示信息。
        score_list (list): 每个元素是一个元组 (title, score)，表示实体及其分数。
    
    返回:
        tuple: 包含三个值 (first_entity, second_entity, match)。
               - first_entity: 分数最低的实体名称。
               - second_entity: 分数第二低的实体名称。
               - match: 是否成功找到两个实体（布尔值）。
    """
    # 初始化变量
    first_entity = None
    second_entity = None
    match = False

    # 构建 hints_dict 和 score_dict，方便快速查找
    hints_dict = {title: hints for title, hints in hints_list}
    score_dict = {title: score for title, score in score_list}

    # 确保 hints_list 和 score_list 中的实体一致
    if set(hints_dict.keys()) != set(score_dict.keys()):
        return first_entity, second_entity, match

    # 按分数升序排序实体
    sorted_entities = sorted(score_dict.items(), key=lambda x: x[1])

    # 找到分数最低的两个实体
    for entity, score in sorted_entities:
        if entity in hints_dict:
            if first_entity is None:
                first_entity = entity
            elif second_entity is None:
                second_entity = entity
                match = True
                break

    return first_entity, second_entity, match



def llm_alter_find_optimal(hints_list, score_list):
    """
    根据 hints_list 和 score_list 找到分数最高的两个实体。
    
    参数:
        hints_list (list): 每个元素是一个元组 (title, hints)，表示实体及其提示信息。
        score_list (list): 每个元素是一个元组 (title, score)，表示实体及其分数。
    
    返回:
        tuple: 包含三个值 (first_entity, second_entity, match)。
               - first_entity: 分数最高的实体名称。
               - second_entity: 分数第二高的实体名称。
               - match: 是否成功找到两个实体（布尔值）。
    """
    # 初始化变量
    first_entity = None
    second_entity = None
    match = False

    # 构建 hints_dict 和 score_dict，方便快速查找
    hints_dict = {title: hints for title, hints in hints_list}
    score_dict = {title: score for title, score in score_list}

    # 确保 hints_list 和 score_list 中的实体一致
    if set(hints_dict.keys()) != set(score_dict.keys()):
        return first_entity, second_entity, match

    # 按分数降序排序实体
    sorted_entities = sorted(score_dict.items(), key=lambda x: x[1], reverse=True)

    # 找到分数最高的两个实体
    for entity, score in sorted_entities:
        if entity in hints_dict:
            if first_entity is None:
                first_entity = entity
            elif second_entity is None:
                second_entity = entity
                match = True
                break

    return first_entity, second_entity, match