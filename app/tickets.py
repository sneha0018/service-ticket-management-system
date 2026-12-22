from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.extensions import db
from app.models import User, Ticket
from app.decorators import role_required

tickets_bp = Blueprint("tickets", __name__, url_prefix="/tickets")


# CREATE TICKET
@tickets_bp.route("", methods=["POST"])
@jwt_required()
def create_ticket():

    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    data = request.get_json()

    if not data:
        return jsonify({"message": "Request body must be JSON"}), 400

    subject = data.get("subject", "").strip()
    description = data.get("description", "").strip()
    priority = data.get("priority", "Medium")

    if not subject or not description:
        return jsonify({
            "message": "Subject and description are required"
        }), 400

    if priority not in ["Low", "Medium", "High"]:
        return jsonify({"message": "Invalid priority"}), 400

    ticket = Ticket(
        user_id=user.id,
        customer_name=user.name,
        email=user.email,
        subject=subject,
        description=description,
        priority=priority,
        status="Open"
    )

    db.session.add(ticket)
    db.session.commit()

    return jsonify({
        "message": "Ticket created successfully",
        "ticket_id": ticket.id,
        "subject": ticket.subject,
        "priority": ticket.priority,
        "status": ticket.status
    }), 201


# GET ALL TICKETS
@tickets_bp.route("/", methods=["GET"])
@jwt_required()
def get_tickets():

    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 5, type=int)

    if page < 1 or limit < 1 or limit > 100:
        return jsonify({"error": "Invalid page or limit"}), 400

    tickets = Ticket.query.paginate(
        page=page,
        per_page=limit,
        error_out=False
    )

    return jsonify({
        "page": page,
        "limit": limit,
        "total_tickets": tickets.total,
        "total_pages": tickets.pages,
        "tickets": [
            {
                "id": ticket.id,
                "subject": ticket.subject,
                "priority": ticket.priority,
                "status": ticket.status
            }
            for ticket in tickets.items
        ]
    }), 200


# GET SINGLE TICKET
@tickets_bp.route("/<int:ticket_id>", methods=["GET"])
@jwt_required()
def get_ticket(ticket_id):

    user_id = int(get_jwt_identity())
    claims = get_jwt()

    ticket = db.session.get(Ticket, ticket_id)

    if not ticket:
        return jsonify({"message": "Ticket not found"}), 404

    if claims.get("role") != "admin" and ticket.user_id != user_id:
        return jsonify({"message": "Access denied"}), 403

    return jsonify({
        "id": ticket.id,
        "customer_name": ticket.customer_name,
        "email": ticket.email,
        "subject": ticket.subject,
        "description": ticket.description,
        "priority": ticket.priority,
        "status": ticket.status,
        "created_at": ticket.created_at.isoformat()
    }), 200


# UPDATE TICKET

# UPDATE TICKET
@tickets_bp.route("/<int:ticket_id>", methods=["PUT"])
@jwt_required()
def update_ticket(ticket_id):

    claims = get_jwt()

    if claims.get("role") != "admin":
        return jsonify({
            "message": "Only admins can update tickets"
        }), 403

    ticket = db.session.get(Ticket, ticket_id)

    if not ticket:
        return jsonify({"message": "Ticket not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict) or not data:
        return jsonify({
            "message": "Request body must be a non-empty JSON object"
        }), 400

    allowed_fields = ["subject", "description", "priority", "status"]

    invalid_fields = set(data.keys()) - set(allowed_fields)

    if invalid_fields:
        return jsonify({
            "message": "Invalid fields provided"
        }), 400

    if "subject" in data:
        if not isinstance(data["subject"], str) or not data["subject"].strip():
            return jsonify({
                "message": "Subject cannot be empty"
            }), 400
        ticket.subject = data["subject"].strip()

    if "description" in data:
        if not isinstance(data["description"], str) or not data["description"].strip():
            return jsonify({
                "message": "Description cannot be empty"
            }), 400
        ticket.description = data["description"].strip()

    if "priority" in data:
        if data["priority"] not in ["Low", "Medium", "High"]:
            return jsonify({"message": "Invalid priority"}), 400
        ticket.priority = data["priority"]

    if "status" in data:
        if data["status"] not in ["Open", "In Progress", "Closed"]:
            return jsonify({"message": "Invalid status"}), 400
        ticket.status = data["status"]

    db.session.commit()

    return jsonify({
        "message": "Ticket updated successfully",
        "ticket_id": ticket.id,
        "subject": ticket.subject,
        "description": ticket.description,
        "status": ticket.status,
        "priority": ticket.priority
    }), 200

# DELETE TICKET
@tickets_bp.route("/<int:ticket_id>", methods=["DELETE"])
@jwt_required()
def delete_ticket(ticket_id):

    claims = get_jwt()

    if claims.get("role") != "admin":
        return jsonify({"message": "Only admins can delete tickets"}), 403

    ticket = db.session.get(Ticket, ticket_id)

    if not ticket:
        return jsonify({"message": "Ticket not found"}), 404

    db.session.delete(ticket)
    db.session.commit()

    return jsonify({"message": "Ticket deleted successfully"}), 200