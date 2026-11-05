#!/bin/bash
# Chạy trong container apache/hadoop:3.3.6 (xem README): dựng cụm một node (HDFS + YARN), nạp 20 Newsgroups,
# chạy WordCount bằng Hadoop Streaming (mapper và reducer bằng awk), có và không Combiner, mỗi cấu hình 3 lần.
export HADOOP_HOME=/opt/hadoop; export PATH=$HADOOP_HOME/bin:$PATH; CONF=$HADOOP_HOME/etc/hadoop
cat > $CONF/core-site.xml <<X
<configuration><property><name>fs.defaultFS</name><value>hdfs://localhost:9000</value></property></configuration>
X
cat > $CONF/hdfs-site.xml <<X
<configuration><property><name>dfs.replication</name><value>1</value></property>
<property><name>dfs.namenode.name.dir</name><value>file:///tmp/nn</value></property>
<property><name>dfs.datanode.data.dir</name><value>file:///tmp/dn</value></property></configuration>
X
cat > $CONF/mapred-site.xml <<X
<configuration><property><name>mapreduce.framework.name</name><value>yarn</value></property>
<property><name>yarn.app.mapreduce.am.env</name><value>HADOOP_MAPRED_HOME=/opt/hadoop</value></property>
<property><name>mapreduce.map.env</name><value>HADOOP_MAPRED_HOME=/opt/hadoop</value></property>
<property><name>mapreduce.reduce.env</name><value>HADOOP_MAPRED_HOME=/opt/hadoop</value></property>
<property><name>mapreduce.map.memory.mb</name><value>512</value></property>
<property><name>mapreduce.reduce.memory.mb</name><value>512</value></property>
<property><name>yarn.app.mapreduce.am.resource.mb</name><value>512</value></property>
<property><name>mapreduce.map.java.opts</name><value>-Xmx384m</value></property>
<property><name>mapreduce.reduce.java.opts</name><value>-Xmx384m</value></property></configuration>
X
cat > $CONF/yarn-site.xml <<X
<configuration><property><name>yarn.nodemanager.aux-services</name><value>mapreduce_shuffle</value></property>
<property><name>yarn.resourcemanager.hostname</name><value>localhost</value></property>
<property><name>yarn.nodemanager.resource.memory-mb</name><value>6144</value></property>
<property><name>yarn.nodemanager.resource.cpu-vcores</name><value>8</value></property>
<property><name>yarn.scheduler.minimum-allocation-mb</name><value>256</value></property>
<property><name>yarn.nodemanager.vmem-check-enabled</name><value>false</value></property>
<property><name>yarn.nodemanager.pmem-check-enabled</name><value>false</value></property></configuration>
X
set -e
hdfs namenode -format -force > /tmp/fmt.log 2>&1
hdfs --daemon start namenode; hdfs --daemon start datanode; yarn --daemon start resourcemanager; yarn --daemon start nodemanager
hdfs dfsadmin -safemode wait
for i in $(seq 1 30); do yarn node -list 2>/dev/null | grep -q RUNNING && break; sleep 3; done
hdfs dfs -mkdir -p /in16 /in4
hdfs dfs -put -f /data/in16/* /in16/; hdfs dfs -put -f /data/in4/* /in4/
hadoop version | head -1; java -version 2>&1 | head -1; echo "nproc $(nproc)"; free -m | sed -n 2p; uname -m
set +e
mkdir -p /tmp/out
for inp in in16 in4; do for comb in true false; do for rep in 1 2 3; do
  tag="${inp}_comb-${comb}_run${rep}"
  hdfs dfs -rm -r -f /o_$tag >/dev/null 2>&1
  if [ "$comb" = "true" ]; then CMB=(-combiner "awk -f reducer.awk"); else CMB=(); fi
  t0=$(date +%s%N)
  hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar -D mapreduce.job.reduces=4 -D mapreduce.job.name=wc-$tag \
     -files /work/mapper.awk,/work/reducer.awk -mapper "awk -f mapper.awk" "${CMB[@]}" -reducer "awk -f reducer.awk" -input /$inp -output /o_$tag > /tmp/out/$tag.log 2>&1
  t1=$(date +%s%N)
  echo "ELAPSED_MS $(( (t1 - t0) / 1000000 ))" >> /tmp/out/$tag.log
  echo "$tag xong $(tail -1 /tmp/out/$tag.log)"
  cp /tmp/out/$tag.log /data/out/
done; done; done
hdfs dfs -cat /o_in16_comb-true_run1/part-* | sort -t$'\t' -k2 -n -r | head -5
echo ALL_DONE
