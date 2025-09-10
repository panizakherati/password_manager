import click
import getpass
from password_manager import PasswordManager
from encryption import SimpleEncryption
@click.group()
def cli():
    """Simple Password Manager CLI"""
    pass

@cli.command()
@click.option('--service', prompt=True, help='Service name (e.g., Gmail)')
@click.option('--username', prompt=True, help='Username or email')
@click.option('--password', prompt=True, hide_input=True, help='Password')
def add(service, username, password):
    """Add a new password"""
    manager = PasswordManager()
    encryptor = SimpleEncryption()
    try:
        pwd = manager.add_password(service, username, encryptor.encrypt(password))
        click.echo(f"✅ Password added for {service}")
    except ValueError as e:
        click.echo(f"❌ Error: {e}", err=True)

@cli.command()
@click.option('--service', prompt=True, help='Service name')
@click.option('--username', default=None, help='Username (optional)')
def get(service, username):
    """Get password for a service"""
    manager = PasswordManager()
    passwords = manager.get_password(service, username)
    decryptor = SimpleEncryption()
    if not passwords:
        click.echo(f"No passwords found for {service}")
        return
    
    click.echo(f"\n📔 Passwords for {service}:")
    for pwd in passwords:
        click.echo(f"  Username: {pwd.username}")
        click.echo(f"  Password: {decryptor.decrypt(pwd.password)}")
        click.echo(f"  Updated: {pwd.updated_at}\n")

@cli.command()
def list():
    """List all services"""
    manager = PasswordManager()
    services = manager.list_all_services()
    
    if services:
        click.echo("\n📋 Stored services:")
        for service in services:
            passwords = manager.get_password(service)
            click.echo(f"  • {service} ({len(passwords)} account(s))")
    else:
        click.echo("No passwords stored yet")

@cli.command()
@click.option('--service', prompt=True, help='Service name')
@click.option('--username', prompt=True, help='Username')
def delete(service, username):
    """Delete a password"""
    manager = PasswordManager()
    if click.confirm(f"Delete password for {service}/{username}?"):
        if manager.delete_password(service, username):
            click.echo(f"✅ Password deleted")
        else:
            click.echo(f"❌ Password not found")

if __name__ == '__main__':
    cli()