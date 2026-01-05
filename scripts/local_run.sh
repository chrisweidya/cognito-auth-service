parent_path=$( cd "$(dirname "${BASH_SOURCE[0]}")" ; pwd -P )
cd "$parent_path"

cd ..

source ./env/.env.local

docker-compose -f docker-compose-local.yml stop
docker-compose -f docker-compose-local.yml build
docker-compose -f docker-compose-local.yml up 