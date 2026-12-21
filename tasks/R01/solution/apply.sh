cat > /app/answer.json <<'J'
{"setups":{"aster":{"memory_gb":22.46,"verdict":"does not fit"},"borea":{"memory_gb":21.96,"verdict":"fits"},"cirrus":{"memory_gb":null,"verdict":"unknown"},"dune":{"memory_gb":16.36,"verdict":"fits"},"ember":{"memory_gb":32.54,"verdict":"does not fit"}},
"claims":{"c1":"theoretical","c2":"verified","c3":"unsupported","c4":"theoretical","c5":"unsupported","c6":"unsupported","c7":"verified","c8":"theoretical"}}
J
echo "Run Dune as two workers. Borea fits with only 0.04 GB to spare. Cirrus can't be judged without its cache size." > /app/answer.md
