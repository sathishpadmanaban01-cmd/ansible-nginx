output "public_ips" {
  value = aws_instance.servers[*].public_ip
}

output "private_ips" {
  value = aws_instance.servers[*].private_ip
}