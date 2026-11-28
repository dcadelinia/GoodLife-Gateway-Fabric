import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

async function main() {
  console.log('Seeding GoodLife Gateway Fabric™ Learning Lab curricula...')
  // Add Prisma model upserts for curricula and initial RBAC roles here
}

main()
  .catch((e) => {
    console.error(e)
    process.exit(1)
  })
  .finally(async () => {
    await prisma.$disconnect()
 })
