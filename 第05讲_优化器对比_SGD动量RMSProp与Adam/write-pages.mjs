export default async ({ slidep }) => {
  const root = 'C:/Users/Administrator/Desktop/PROCESS/course/第05讲_优化器对比_SGD动量RMSProp与Adam';
  const deck = await slidep.open(root + '/第05讲_优化器脉络.pptx');
  for (const source of ['04.slide', '05.slide']) {
    const receipt = await deck.page.append({ dslFile: root + '/slides/' + source });
    console.log(JSON.stringify({ source, ...receipt }));
  }
};