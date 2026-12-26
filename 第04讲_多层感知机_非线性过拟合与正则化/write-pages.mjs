export default async ({ slidep }) => {
  const root = 'C:/Users/Administrator/Desktop/PROCESS/course/第04讲_多层感知机_非线性过拟合与正则化';
  const deck = await slidep.open(root + '/第04讲_多层感知机_过拟合与正则化.pptx');
  for (const [number, index] of [['02', 1], ['04', 3]]) {
    const result = await deck.page.replace({ pageIndex: index, dslFile: root + '/slides/' + number + '.slide' });
    console.log(JSON.stringify({ page: number, index: result.pageIndex, slideCount: result.slideCount }));
  }
  return { corrected: 2 };
};