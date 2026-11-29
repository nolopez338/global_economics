// Compatibility CLI; export intentionally requires an explicit invocation.
const engine=require('./survey/developer/export-survey-simulation.cjs');
module.exports=engine;
if(require.main===module) engine.main();
