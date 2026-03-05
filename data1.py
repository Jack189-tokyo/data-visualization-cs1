import pandas as pd
import matplotlib.pyplot as plt

# 尝试设置中文字体，以防你在图表中需要显示中文
# 如果你的系统中没有 SimHei 字体，可以尝试 'Microsoft YaHei' 或直接注释掉这两行使用默认英文
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False

def main():
    # 1. 读取数据
    file_path = 'life-expectancy.csv'
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"错误：在当前目录下未找到文件 {file_path}")
        return

    # 2. 数据预处理
    # 获取预期寿命这一列的列名（通常是第4列，索引为3）
    # 原始列名很长，我们将其重命名为 'LifeExpectancy' 方便后续操作
    original_col_name = df.columns[3]
    df.rename(columns={original_col_name: 'LifeExpectancy'}, inplace=True)

    # 3. 准备绘图
    plt.figure(figsize=(16, 9), dpi=100) # 设置画布大小和分辨率

    # 获取所有唯一的实体（国家/地区）列表
    entities = df['Entity'].unique()
    n_entities = len(entities)

    # 4. 绘制折线
    print(f"正在处理 {len(entities)} 个国家/地区的数据并绘图...")

    # 这里的策略是：先画所有普通国家（灰色背景），最后画 'World'（红色高亮）
    # 这样可以确保 'World' 的线条在最上层，不会被遮挡
    
    # 筛选出 World 的数据
    world_df = df[df['Entity'] == 'World']
    
    # 遍历绘制其他所有实体
    for i, entity in enumerate(entities):
        if entity == 'World':
            continue # 跳过 World，稍后单独画
        
        entity_data = df[df['Entity'] == entity]
        
        # 使用 colormap 生成颜色
        # 使用 'viridis' colormap，它包含从紫色到黄色的渐变，色彩协调且与红色的 World 线条对比明显
        color = plt.cm.viridis(i / n_entities)
        
        # 绘制线条：使用生成的颜色，稍微提高透明度以便看到颜色
        plt.plot(entity_data['Year'], entity_data['LifeExpectancy'], 
                 color=color, alpha=0.3, linewidth=1, label='_nolegend_')

    # 绘制 World 线条：红色，不透明，线宽 3
    if not world_df.empty:
        plt.plot(world_df['Year'], world_df['LifeExpectancy'], 
                 color='#D32F2F', linewidth=3, label='World (世界平均)')

    # 5. 设置图表细节
    plt.title('各国预期寿命随时间变化趋势 (Life Expectancy Over Time)', fontsize=20, pad=20)
    plt.xlabel('年份 (Year)', fontsize=14)
    plt.ylabel('预期寿命 (Life Expectancy)', fontsize=14)
    
    # 设置坐标轴范围
    plt.xlim(df['Year'].min(), df['Year'].max())
    plt.ylim(0, df['LifeExpectancy'].max() + 5)

    # 添加网格线
    plt.grid(True, linestyle='--', alpha=0.6)

    # 添加图例 (只显示 World)
    plt.legend(fontsize=12, loc='upper left')

    # 自动调整布局，防止标签被遮挡
    plt.tight_layout()

    # 6. 显示图表
    print("绘图完成，正在显示窗口...")
    plt.show()

if __name__ == "__main__":
    main()